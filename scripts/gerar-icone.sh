#!/usr/bin/env bash
# Gera Resources/AppIcon.icns a partir de Resources/AppIcon.svg.
# Uso: scripts/gerar-icone.sh      (requer rsvg-convert: brew install librsvg)
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SVG="$ROOT/Resources/AppIcon.svg"
ICNS="$ROOT/Resources/AppIcon.icns"

command -v rsvg-convert >/dev/null 2>&1 || { echo "rsvg-convert ausente. Instale com: brew install librsvg" >&2; exit 1; }

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
SET="$TMP/AppIcon.iconset"
mkdir -p "$SET"

for size in 16 32 128 256 512; do
  rsvg-convert -w "$size" -h "$size" "$SVG" -o "$SET/icon_${size}x${size}.png"
  rsvg-convert -w "$((size * 2))" -h "$((size * 2))" "$SVG" -o "$SET/icon_${size}x${size}@2x.png"
done

iconutil --convert icns --output "$ICNS" "$SET"
echo "Ícone gerado em: $ICNS"
