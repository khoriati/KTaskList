#!/usr/bin/env bash
# Monta o build da Mac App Store: binário universal, App Sandbox, assinatura
# Apple Distribution e pacote .pkg assinado.
#
# Uso:
#   scripts/build-store.sh            build assinado para a loja em dist/store/
#   scripts/build-store.sh --local    mesmo bundle com sandbox, assinatura ad-hoc, sem .pkg
#                                     (para testar o comportamento em sandbox nesta máquina)
#   scripts/build-store.sh --validate build + validação do .pkg na App Store Connect
#   scripts/build-store.sh --upload   build + envio do .pkg para a App Store Connect
#
# Variáveis (todas opcionais; nenhum segredo fica no repositório):
#   KTASKLIST_SIGN_APP   identidade de assinatura do app   (padrão: a "Apple Distribution" do chaveiro)
#   KTASKLIST_SIGN_PKG   identidade de assinatura do .pkg  (padrão: "3rd Party Mac Developer Installer"
#                        ou "Mac Installer Distribution" do chaveiro)
#   KTASKLIST_PROFILE    perfil de provisionamento da Mac App Store (.provisionprofile); sem ele o
#                        build é aceito no envio, mas não pode ser usado no TestFlight
#   KTASKLIST_BUILD      CFBundleVersion deste envio (padrão: o do Info.plist); precisa crescer a
#                        cada envio da mesma versão
#   ASC_KEY_ID, ASC_ISSUER_ID   chave da App Store Connect API para --validate/--upload; o arquivo
#                        AuthKey_<ASC_KEY_ID>.p8 deve estar em ~/.appstoreconnect/private_keys/
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/dist/store"
APP="$OUT/KTaskList.app"
PLIST="$APP/Contents/Info.plist"
MODE="${1:-}"

case "$MODE" in
  ""|--local|--validate|--upload) ;;
  *) echo "Opção desconhecida: $MODE (use --local, --validate ou --upload)" >&2; exit 64 ;;
esac

fail() { echo "✖ $1" >&2; exit 1; }
step() { echo "▸ $1"; }

# Primeira identidade válida do chaveiro cujo nome começa com um dos prefixos dados.
find_identity() {
  local policy="$1"; shift
  local prefix
  for prefix in "$@"; do
    security find-identity -v -p "$policy" 2>/dev/null \
      | sed -n "s/.*\"\\(${prefix}[^\"]*\\)\".*/\\1/p" | head -1 | grep . && return 0
  done
  return 1
}

cd "$ROOT"

# ---------------------------------------------------------------- identidades

if [ "$MODE" = "--local" ]; then
  SIGN_APP="-"
else
  SIGN_APP="${KTASKLIST_SIGN_APP:-$(find_identity codesigning "Apple Distribution" "3rd Party Mac Developer Application" || true)}"
  [ -n "$SIGN_APP" ] || fail "Nenhuma identidade 'Apple Distribution' no chaveiro. Crie em Xcode → Settings → Accounts → Manage Certificates."
  SIGN_PKG="${KTASKLIST_SIGN_PKG:-$(find_identity basic "3rd Party Mac Developer Installer" "Mac Installer Distribution" || true)}"
fi

# ---------------------------------------------------------------- compilação

# O SwiftPM grava no binário o SDK igual à versão mínima (14.0); a loja confere o SDK
# real usado no build, então ele é declarado explicitamente na linkedição.
MIN_OS="$(/usr/libexec/PlistBuddy -c 'Print :LSMinimumSystemVersion' Resources/Info.plist)"
SDK_VERSION="$(xcrun --sdk macosx --show-sdk-version)"
BUILD_FLAGS=(-c release --arch arm64 --arch x86_64
  -Xlinker -platform_version -Xlinker macos -Xlinker "$MIN_OS" -Xlinker "$SDK_VERSION")

step "Compilando binário universal (arm64 + x86_64, SDK $SDK_VERSION, mínimo macOS $MIN_OS)"
swift build "${BUILD_FLAGS[@]}" 2>&1 | grep -v "x86_64 architecture is deprecated" | tail -2
BIN="$(swift build "${BUILD_FLAGS[@]}" --show-bin-path)/KTaskList"
[ -x "$BIN" ] || fail "Binário não encontrado em $BIN"

[ -f "Resources/AppIcon.icns" ] || fail "Resources/AppIcon.icns ausente (a loja exige ícone). Rode scripts/gerar-icone.sh."

# ---------------------------------------------------------------- bundle

step "Montando $APP"
rm -rf "$OUT"
mkdir -p "$APP/Contents/MacOS" "$APP/Contents/Resources"
cp "$BIN" "$APP/Contents/MacOS/KTaskList"
cp "Resources/Info.plist" "$PLIST"
cp "Resources/AppIcon.icns" "$APP/Contents/Resources/AppIcon.icns"
echo -n "APPL????" > "$APP/Contents/PkgInfo"

if [ -n "${KTASKLIST_BUILD:-}" ]; then
  /usr/libexec/PlistBuddy -c "Set :CFBundleVersion $KTASKLIST_BUILD" "$PLIST"
fi
# Chaves que o Xcode grava em todo build enviado à loja.
SDK_BUILD="$(xcrun --sdk macosx --show-sdk-build-version)"
XCODE_BUILD="$(xcodebuild -version | awk '/Build version/ {print $3}')"
XCODE_VERSION="$(xcodebuild -version | awk '/^Xcode/ {print $2}')"
XCODE_CODE="$(echo "$XCODE_VERSION" | awk -F. '{printf "%02d%d%d", $1, $2 + 0, $3 + 0}')"
add_key() { /usr/libexec/PlistBuddy -c "Add :$1 $2 $3" "$PLIST" 2>/dev/null || /usr/libexec/PlistBuddy -c "Set :$1 $3" "$PLIST"; }
add_key DTPlatformName string macosx
add_key DTPlatformVersion string "$SDK_VERSION"
add_key DTPlatformBuild string "$SDK_BUILD"
add_key DTSDKName string "macosx$SDK_VERSION"
add_key DTSDKBuild string "$SDK_BUILD"
add_key DTXcode string "$XCODE_CODE"
add_key DTXcodeBuild string "$XCODE_BUILD"
add_key DTCompiler string com.apple.compilers.llvm.clang.1_0
add_key BuildMachineOSBuild string "$(sw_vers -buildVersion)"
/usr/libexec/PlistBuddy -c "Add :CFBundleSupportedPlatforms array" "$PLIST" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Add :CFBundleSupportedPlatforms:0 string MacOSX" "$PLIST" 2>/dev/null || true

VERSION="$(/usr/libexec/PlistBuddy -c 'Print :CFBundleShortVersionString' "$PLIST")"
BUILD="$(/usr/libexec/PlistBuddy -c 'Print :CFBundleVersion' "$PLIST")"
BUNDLE_ID="$(/usr/libexec/PlistBuddy -c 'Print :CFBundleIdentifier' "$PLIST")"

# ---------------------------------------------------------------- entitlements e perfil

ENTITLEMENTS="$OUT/KTaskList.entitlements"
cp "Resources/KTaskList.entitlements" "$ENTITLEMENTS"

if [ "$MODE" != "--local" ] && [ -n "${KTASKLIST_PROFILE:-}" ]; then
  [ -f "$KTASKLIST_PROFILE" ] || fail "Perfil não encontrado: $KTASKLIST_PROFILE"
  step "Embutindo o perfil de provisionamento"
  PROFILE_PLIST="$OUT/profile.plist"
  security cms -D -i "$KTASKLIST_PROFILE" > "$PROFILE_PLIST" 2>/dev/null
  APP_IDENTIFIER="$(/usr/libexec/PlistBuddy -c 'Print :Entitlements:com.apple.application-identifier' "$PROFILE_PLIST")"
  TEAM_ID="$(/usr/libexec/PlistBuddy -c 'Print :Entitlements:com.apple.developer.team-identifier' "$PROFILE_PLIST")"
  rm -f "$PROFILE_PLIST"
  [ "$APP_IDENTIFIER" = "$TEAM_ID.$BUNDLE_ID" ] || fail "O perfil é de '$APP_IDENTIFIER', mas o app é '$TEAM_ID.$BUNDLE_ID'."
  cp "$KTASKLIST_PROFILE" "$APP/Contents/embedded.provisionprofile"
  /usr/libexec/PlistBuddy -c "Add :com.apple.application-identifier string $APP_IDENTIFIER" "$ENTITLEMENTS"
  /usr/libexec/PlistBuddy -c "Add :com.apple.developer.team-identifier string $TEAM_ID" "$ENTITLEMENTS"
elif [ "$MODE" != "--local" ]; then
  echo "  (sem KTASKLIST_PROFILE: o build não poderá ser distribuído pelo TestFlight)"
fi

# ---------------------------------------------------------------- assinatura do app

# A loja recusa pacotes com arquivos legíveis só pelo dono (erro 90255); o perfil
# costuma ser guardado com permissão restrita.
chmod -R u+rwX,go+rX,go-w "$APP"
xattr -cr "$APP"
if [ "$SIGN_APP" = "-" ]; then
  step "Assinando (ad-hoc, com sandbox)"
  codesign --force --options runtime --entitlements "$ENTITLEMENTS" --sign - "$APP"
else
  step "Assinando com: $SIGN_APP"
  codesign --force --options runtime --timestamp --entitlements "$ENTITLEMENTS" --sign "$SIGN_APP" "$APP"
fi
codesign --verify --strict --verbose=1 "$APP" 2>&1 | sed 's/^/  /'
codesign -d --entitlements - --xml "$APP" 2>/dev/null | grep -q "com.apple.security.app-sandbox" \
  || fail "O bundle assinado não traz o entitlement de sandbox."
echo "  ✔ $APP · versão $VERSION ($BUILD) · $(lipo -archs "$APP/Contents/MacOS/KTaskList")"

if [ "$MODE" = "--local" ]; then
  echo "Build local com sandbox pronto. Teste com: open \"$APP\""
  exit 0
fi

# ---------------------------------------------------------------- pacote

if [ -z "$SIGN_PKG" ]; then
  cat >&2 <<EOF
✖ Nenhum certificado de instalador no chaveiro; o .pkg da loja não pode ser assinado.
  O app em $APP já está assinado para distribuição.
  Crie o certificado "Mac Installer Distribution" (Xcode → Settings → Accounts →
  Manage Certificates → +) e rode este script de novo. Veja docs/store/README.md.
EOF
  exit 2
fi

PKG="$OUT/KTaskList-$VERSION-$BUILD.pkg"
step "Gerando o pacote assinado com: $SIGN_PKG"
productbuild --component "$APP" /Applications --sign "$SIGN_PKG" "$PKG" >/dev/null
pkgutil --check-signature "$PKG" | sed -n '1,4p' | sed 's/^/  /'
echo "  ✔ $PKG"

# ---------------------------------------------------------------- validação / envio

if [ "$MODE" = "--validate" ] || [ "$MODE" = "--upload" ]; then
  [ -n "${ASC_KEY_ID:-}" ] && [ -n "${ASC_ISSUER_ID:-}" ] \
    || fail "Defina ASC_KEY_ID e ASC_ISSUER_ID (chave da App Store Connect API) para $MODE."
  if [ "$MODE" = "--validate" ]; then
    step "Validando na App Store Connect"
    xcrun altool --validate-app "$PKG" --type macos --api-key "$ASC_KEY_ID" --api-issuer "$ASC_ISSUER_ID"
  else
    step "Enviando para a App Store Connect"
    xcrun altool --upload-app -f "$PKG" --type macos --api-key "$ASC_KEY_ID" --api-issuer "$ASC_ISSUER_ID"
  fi
else
  echo "Pacote pronto. Valide com --validate e envie com --upload (ou pelo app Transporter)."
fi
