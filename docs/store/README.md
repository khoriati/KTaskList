# Publicação na Mac App Store

Material para publicar o KTaskList na loja: textos da ficha e o que ainda falta
no projeto para o envio ser aceito.

| Arquivo | Conteúdo |
|---|---|
| [listing.pt-BR.md](listing.pt-BR.md) | Ficha em português (Brasil): nome, subtítulo, descrição, palavras-chave, URLs |
| [listing.en-US.md](listing.en-US.md) | Ficha em inglês (EUA) |
| [../privacidade.md](../privacidade.md) · [../en/privacy.md](../en/privacy.md) | Política de privacidade (URL exigida pela loja) |

## Caminho até a loja

```mermaid
flowchart LR
    A["Conta no Apple<br/>Developer Program"] --> B["Ajustes no app<br/>sandbox · ícone · Info.plist"]
    B --> C["Build assinado<br/>Apple Distribution + .pkg"]
    C --> D["App Store Connect<br/>ficha pt-BR e en-US"]
    D --> E["Capturas de tela<br/>e privacidade"]
    E --> F["Envio para revisão"]
    F --> G(["Publicado"])
```

## Estado atual × exigido pela loja

Conferido em 2026-12-14 com `scripts/build-store.sh` e na App Store Connect. Na
loja en-US o nome é `KTaskList: Mind Map Tasks`, porque `KTaskList` já pertence a
outra conta nesse idioma.

| Item | Exigido pela Mac App Store | Situação |
|---|---|---|
| App Sandbox | `com.apple.security.app-sandbox` | Pronto — `Resources/KTaskList.entitlements` |
| Acesso a arquivos | Só o que o usuário escolhe | Pronto — `files.user-selected.read-only` |
| Assinatura do app | Certificado *Apple Distribution*, hardened runtime | Pronto — `scripts/build-store.sh` |
| Binário | Universal recomendado, SDK atual | Pronto — arm64 + x86_64, mínimo macOS 14 |
| Ícone | ICNS com 512 × 512 e 512 × 512@2x | Pronto — `Resources/AppIcon.icns` |
| `Info.plist` | Categoria e declaração de criptografia | Pronto — `LSApplicationCategoryType`, `ITSAppUsesNonExemptEncryption` |
| Tela Sobre | Autoria, licença, privacidade e suporte acessíveis no app | Pronto — menu ⋯ → Sobre o KTaskList |
| Migração de dados | Usuários da versão das Releases | Pronto — Configurações → Dados → Importar de outra pasta… |
| Política de privacidade | URL pública | Pronto — [khoriati.github.io/KTaskList/privacidade](https://khoriati.github.io/KTaskList/privacidade/) · [en](https://khoriati.github.io/KTaskList/en/privacy/) |
| Site e suporte | URLs de marketing e de suporte | Pronto — [GitHub Pages](https://khoriati.github.io/KTaskList/), gerado por `scripts/gerar-site.py` |
| Textos da ficha | Nome, subtítulo, descrição, palavras-chave, URLs | Pronto — [pt-BR](listing.pt-BR.md) · [en-US](listing.en-US.md) |
| Assinatura do `.pkg` | Certificado *Mac Installer Distribution* | Pronto — criado em 2026-12-14, no chaveiro de login |
| Perfil de provisionamento | Perfil *Mac App Store* do bundle id | Pronto — "KTaskList Mac App Store", em `~/.appstoreconnect/ktasklist/` |
| App ID | Identificador `br.com.khori.ktasklist` registrado | Pronto — registrado em 2026-12-14 |
| Registro do app | Registro na App Store Connect | Pronto — criado em 2026-12-14 (SKU `ktasklist-macos`, idioma principal pt-BR) |
| Build | Pacote validado e enviado | Pronto — 1.1.0 (2), vinculado à versão |
| Ficha | Textos, categorias, preço, territórios, classificação etária | Pronto — pt-BR e en-US, gratuito, 174 territórios, 4+ |
| Privacidade do app | Rótulo publicado | Pronto — "Dados não coletados" |
| Capturas de tela | Ao menos uma, em 1280 × 800, 1440 × 900, 2560 × 1600 ou 2880 × 1800 | Pronto — [screenshots/](screenshots/), duas capturas por idioma |
| Contato para a revisão | Nome, telefone e e-mail | Pronto |
| Envio para revisão | Versão submetida | Enviado em 2026-12-14 — versão 1.1.0 (2) aguardando revisão |
| China continental | *Avaliação de segurança* e *Conteúdo sintético ou gerado por IA* em Conformidade do app | **Fora da distribuição** — território retirado até os dois formulários serem preenchidos |
| União Europeia | *Regulamento dos Serviços Digitais* (status de comerciante) em Conformidade do app | **Conferir** — declaração da conta, feita pelo titular |
| Idioma da interface | — | Somente português; declarado na ficha en-US |

## Passo a passo do envio

Certificado de instalador, App ID e perfil já existem na conta. A chave privada
do certificado de instalador e o perfil ficam fora do repositório, em
`~/.appstoreconnect/ktasklist/` (inclua essa pasta no backup da máquina; em outro
Mac, importe `mac_installer.key` e `mac_installer.cer` no chaveiro).

1. **Registro do app.** Já existe na
   [App Store Connect](https://appstoreconnect.apple.com) (só pode ser criado pelo
   site; a API pública não permite). A ficha segue
   [listing.pt-BR.md](listing.pt-BR.md) e [listing.en-US.md](listing.en-US.md).
2. **Build e pacote.**

   ```bash
   export KTASKLIST_PROFILE="$HOME/.appstoreconnect/ktasklist/KTaskList_Mac_App_Store.provisionprofile"
   scripts/build-store.sh                 # gera dist/store/KTaskList-<versão>-<build>.pkg
   ```

3. **Validação e envio.** A chave da App Store Connect API fica em
   `~/.appstoreconnect/private_keys/AuthKey_<id>.p8`; informe o id e o emissor por
   variável de ambiente (nunca no repositório).

   ```bash
   export ASC_KEY_ID=<id da chave> ASC_ISSUER_ID=<id do emissor>
   scripts/build-store.sh --validate      # confere o pacote sem publicar nada
   scripts/build-store.sh --upload        # envia o build para a App Store Connect
   ```

   A cada novo envio da mesma versão, aumente o número do build:
   `KTASKLIST_BUILD=3 scripts/build-store.sh --upload`.
4. **Revisão.** Na versão em preparação, selecione o build enviado, confira as
   capturas e o contato em *Informações de revisão do app* e clique em *Adicionar
   para revisão*.

O certificado de instalador e o perfil vencem em 2027; renove-os em
[Certificates, Identifiers & Profiles](https://developer.apple.com/account/resources)
ou em Xcode → Settings → Accounts → *Manage Certificates*.

Para testar o comportamento em sandbox sem certificado algum:
`scripts/build-store.sh --local` e abra `dist/store/KTaskList.app`.

## Comportamento em sandbox

- **Pasta de dados.** Passa a ser
  `~/Library/Containers/br.com.khori.ktasklist/Data/Library/Application Support/KTaskList/`.
  Quem usa a versão das Releases traz os itens por Configurações → Dados →
  *Importar de outra pasta…* (acrescenta, não substitui).
- **Lembretes "só o dia".** O `ReminderScheduler` observa a notificação
  distribuída `com.apple.screenIsUnlocked`; os eventos de `NSWorkspace` (login,
  wake) não dependem dela. Validar o desbloqueio de tela no build da loja.
- **Iniciar com o login.** `SMAppService` exige o bundle assinado para
  distribuição; testar no build instalado pelo TestFlight ou pela loja.
- **Variáveis de ambiente.** `KTASKLIST_DATA_DIR` apontando para fora do contêiner
  não funciona em sandbox; é um recurso de desenvolvimento.

## Regras da ficha que costumam causar rejeição

- Não citar outros apps, marcas ou plataformas concorrentes na descrição.
- Não colocar preço nem "grátis" no nome, no subtítulo, no ícone ou nas capturas;
  na descrição é permitido (e é onde a ficha informa que o app é gratuito).
- Capturas devem mostrar o app em uso real, não só arte promocional.
- As *Notas para a revisão* devem explicar que o app vive na barra de menu e não
  aparece no Dock (já está nos textos da ficha).
