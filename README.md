<div align="center">

**Português (Brasil)** · [English](README.en.md)

<img src="docs/assets/hero-pt.svg" alt="KTaskList — suas tarefas em um mapa mental, direto na barra de menu do Mac" width="100%">

<br><br>

[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-22c55e)](LICENSE)
[![Preço: gratuito](https://img.shields.io/badge/pre%C3%A7o-gratuito-22c55e)](#gratuito-e-de-código-aberto)
[![Código aberto](https://img.shields.io/badge/c%C3%B3digo-aberto-6366f1?logo=github)](https://github.com/khoriati/KTaskList)
[![macOS 14+](https://img.shields.io/badge/macOS-14%2B-0f172a?logo=apple)](#instalação)
[![Swift 5.9+](https://img.shields.io/badge/Swift-5.9%2B-f05138?logo=swift&logoColor=white)](Package.swift)
[![CI](https://github.com/khoriati/KTaskList/actions/workflows/ci.yml/badge.svg)](https://github.com/khoriati/KTaskList/actions/workflows/ci.yml)
[![Última versão](https://img.shields.io/github/v/release/khoriati/KTaskList?label=vers%C3%A3o)](https://github.com/khoriati/KTaskList/releases/latest)

**[Baixar](https://github.com/khoriati/KTaskList/releases/latest)** ·
**[Código-fonte](https://github.com/khoriati/KTaskList)** ·
**[Site](https://khoriati.github.io/KTaskList/)** ·
**[Privacidade](https://khoriati.github.io/KTaskList/privacidade/)** ·
**[Suporte](https://khoriati.github.io/KTaskList/suporte/)**

</div>

---

**KTaskList** é um gerenciador de tarefas nativo para **macOS 14+** que vive na
**barra de menu** e organiza os itens como um **mapa mental**. Cada item, em
qualquer nível, tem notas em Markdown, lembrete, anexos e sub-itens. Sem conta,
sem nuvem, sem permissões especiais: os dados ficam em um arquivo JSON legível na
sua pasta de usuário.

## Gratuito e de código aberto

> [!NOTE]
> O KTaskList é **100% gratuito** — sem anúncios, sem compras dentro do app, sem
> assinatura — e **de código aberto** sob a [licença MIT](LICENSE).
> Todo o código está em **<https://github.com/khoriati/KTaskList>**: leia, audite,
> compile, modifique e redistribua à vontade.

<img src="docs/assets/numeros-pt.svg" alt="KTaskList em números: R$ 0, 0 contas, 0 requisições de rede, 0 permissões, 0 dependências externas, 39 testes automatizados" width="100%">

## Sumário

- [Recursos](#recursos)
- [Instalação](#instalação)
- [Como usar](#como-usar)
  - [Mapa mental](#mapa-mental)
  - [Atalhos de teclado](#atalhos-de-teclado)
  - [Notas em Markdown](#notas-em-markdown)
  - [Lembretes](#lembretes)
  - [Anexos](#anexos)
- [Dados e privacidade](#dados-e-privacidade)
- [Por dentro](#por-dentro)
- [Desenvolvimento](#desenvolvimento)
- [Documentação](#documentação)
- [Solução de problemas](#solução-de-problemas)
- [Contribuindo](#contribuindo)
- [Sobre, créditos e aviso legal](#sobre-créditos-e-aviso-legal)
- [Licença](#licença)

## Recursos

<img src="docs/assets/recursos-pt.svg" alt="Recursos: mapa mental, notas em Markdown, lembretes, anexos, barra de menu e local-first" width="100%">

<p align="center">
  <img src="docs/store/screenshots/01-mapa.png" alt="Mapa mental do KTaskList com um projeto, sub-itens, lembretes e item atrasado" width="88%"><br>
  <sub>Tela real do app: mapa mental na janela destacada.</sub>
</p>

```mermaid
mindmap
  root((KTaskList))
    Organizar
      Mapa mental
      Lista em outline
      Arrastar e soltar
      Sub-níveis configuráveis
    Detalhar
      Notas em Markdown
      Anexos
      Progresso dos sub-itens
    Lembrar
      Hora exata
      Só o dia
      Adiar e concluir
      Aviso de atraso
    Encontrar
      Pendentes
      Concluídas
      Atrasadas
    Confiar
      Arquivo JSON local
      Backup automático
      Sem rede e sem conta
      Código aberto
```

- **Barra de menu**: ícone com contador de pendentes; o clique abre o painel.
  O ícone vira um sino enquanto houver alerta de lembrete aberto.
- **Mapa mental** (visão padrão): raízes à esquerda, sub-itens à direita, conectores
  coloridos por árvore. Arrastar-e-soltar move sub-árvores inteiras, reordena
  irmãos e promove itens a raiz. Recolher/expandir por nó, zoom de 50 % a 160 %.
- **Lista (outline)**: visão alternativa com todos os níveis.
- **Filtros rápidos**: Pendentes, Concluídas e Atrasadas, com contadores. Os
  ancestrais dos itens filtrados são mantidos para preservar o caminho.
- **Detalhe do item**: título, notas, lembrete, anexos, sub-itens com barra de
  progresso, trilha de ancestrais e exclusão.
- **Notas em Markdown** com editor WYSIWYG (títulos, ênfase, código, listas,
  citações, links) e regras de digitação automáticas.
- **Lembretes** com horário exato ou "só o dia", em janela própria (não usa as
  notificações do sistema, portanto não pede permissão).
- **Anexos** por seletor de arquivos, arrastar-e-soltar ou colar (imagens).
- **Janela destacada**: o mesmo conteúdo em uma janela normal e redimensionável.
- **Limite de sub-níveis** configurável (padrão 3) e **iniciar com o login**.
- **Tela Sobre** (menu ⋯ → Sobre o KTaskList): versão, licença, links para o
  código-fonte, política de privacidade e créditos.
- **Local-first**: um único `tasks.json` legível, com backup automático.

### Anatomia da interface

```mermaid
flowchart LR
    menu["Barra de menu<br/>☑ 7 pendentes"]
    menu -- clique --> popover

    subgraph popover["Painel (ou janela destacada)"]
        direction TB
        toolbar["Novo item raiz… (+) · ⋯<br/>Filtros: Pendentes 7 · Concluídas 3 · Atrasadas 1<br/>Visão: Mapa | Lista"]
        toolbar --> mapa

        subgraph mapa["Mapa mental"]
            direction LR
            px["Projeto X<br/>📎 2 · ⏰"] --> lr["Levantar requisitos ✓"] --> ec["Entrevistar cliente"]
            px --> pt["Prototipar tela<br/>atrasado há 2 d"]
            casa["Casa"] --> pc["Pagar contas"]
        end

        mapa --> rodape["1 atrasado(s) · zoom − 100 % +"]
    end

    style pt stroke:#d33,stroke-width:2px
    style lr stroke-dasharray: 4 3,opacity:0.6
```

## Instalação

| Requisito | Valor |
|---|---|
| Sistema | macOS 14 (Sonoma) ou superior |
| Processador | Apple Silicon (arm64) no binário publicado; Intel compilando do código |
| Idioma da interface | Português (Brasil) |
| Preço | Gratuito |

> [!IMPORTANT]
> A publicação na **Mac App Store** está em preparação. Até lá, o canal oficial
> são as [Releases do GitHub](https://github.com/khoriati/KTaskList/releases/latest).

### Baixar o binário

1. Baixe `KTaskList-<versão>-arm64.zip` na página de
   [Releases](https://github.com/khoriati/KTaskList/releases/latest).
2. Descompacte e mova `KTaskList.app` para `/Applications`.
3. Na primeira abertura o Gatekeeper avisa que o app é de um desenvolvedor não
   identificado (a assinatura do binário das Releases é ad-hoc, sem certificado
   Apple). Clique com o botão direito em `KTaskList.app` → **Abrir** → **Abrir**,
   ou remova a quarentena no Terminal:

   ```bash
   xattr -dr com.apple.quarantine /Applications/KTaskList.app
   ```

Cada release traz o `.sha256` do zip; confira com `shasum -a 256 -c`.

### Compilar a partir do código

Necessita das **Command Line Tools do Xcode** (ou Xcode 15+). Em Macs Intel esta
é a única opção.

```bash
xcode-select --install                 # uma vez, se ainda não tiver as ferramentas
git clone https://github.com/khoriati/KTaskList.git
cd KTaskList
scripts/check-env.sh                   # confere macOS, Swift e codesign
scripts/build-app.sh --install         # compila em release e copia para /Applications
open /Applications/KTaskList.app
```

O app não aparece no Dock (`LSUIElement`): procure o ícone ☑ na barra de menu.

Para iniciar com o login, use o menu ⋯ → **Iniciar com o login** (usa
`SMAppService`, sem itens de login manuais).

## Como usar

### Mapa mental

| Ação | Como |
|---|---|
| Criar item raiz | Campo "Novo item raiz…" no topo, Enter ou botão + |
| Criar sub-item | Passar o cursor no card → botão **+**; ou selecionar e Tab |
| Criar item irmão | Selecionar e Enter; ou menu de contexto |
| Editar título inline | Enter confirma, Esc cancela; perder o foco confirma |
| Abrir detalhe | Duplo clique; ou selecionar e **O** |
| Concluir / reabrir | Botão ○ no card; ou selecionar e Espaço |
| Recolher / expandir | Botão ao lado direito do card (mostra quantos itens estão ocultos) |
| Mover para dentro de outro | Arrastar o card e soltar no **centro** do destino |
| Reordenar / mudar de pai | Arrastar e soltar na **borda superior ou inferior** de outro card |
| Tornar raiz | Arrastar e soltar no fundo do mapa |
| Mover sem arrastar | Menu de contexto → Mover para… / Mover para cima / para baixo |
| Zoom | Controles − / + no rodapé |

Cores durante o arrasto indicam se a soltura é válida. Soltar um item dentro de
si mesmo ou além do limite de níveis é recusado com um aviso.

### Atalhos de teclado

Com um card selecionado no mapa:

| Tecla | Ação |
|---|---|
| <kbd>Tab</kbd> | Novo sub-item |
| <kbd>Enter</kbd> | Novo item irmão |
| <kbd>Espaço</kbd> | Concluir / reabrir |
| <kbd>O</kbd> | Abrir detalhe |
| <kbd>⌫</kbd> / <kbd>Delete</kbd> | Excluir (pede confirmação) |
| <kbd>Esc</kbd> | Limpar seleção |

No editor de notas: <kbd>⌘B</kbd> negrito, <kbd>⌘I</kbd> itálico, <kbd>⌘E</kbd>
código inline, <kbd>⌘⇧X</kbd> tachado. Configurações: <kbd>⌘,</kbd> (ou menu ⋯).

### Notas em Markdown

O texto é **salvo como Markdown** no JSON e **editado já renderizado**. Colar um
texto Markdown converte na hora. Regras de digitação:

| Digitar no início da linha | Resultado |
|---|---|
| `# `, `## `, `### ` | Título 1, 2, 3 |
| `- ` ou `* ` | Lista com marcador |
| `1. ` | Lista numerada |
| `> ` | Citação |
| ```` ``` ```` | Bloco de código (Enter em linha vazia sai do bloco) |
| `**texto**`, `*texto*`, `` `texto` ``, `~~texto~~` | Aplica o estilo ao fechar o marcador |

Enter em um item de lista vazio encerra a lista. O subconjunto suportado está
descrito em [docs/arquitetura.md](docs/arquitetura.md#editor-de-notas-markdown-wysiwyg).

### Lembretes

Cada item pode ter um lembrete, definido na tela de detalhe:

- **Com horário**: o alerta abre na data/hora exata (verificação a cada 20 s).
  Lembretes perdidos com o Mac dormindo aparecem ao acordar ou desbloquear.
- **Só o dia**: o alerta abre quando você faz login, desbloqueia a tela, o Mac
  acorda ou o app é aberto naquele dia (ou depois, se perdido).

```mermaid
stateDiagram-v2
    state "Agendado" as Agendado
    state "Vencido" as Vencido
    state "Alerta aberto" as Alerta
    state "Dispensado" as Dispensado
    state "Concluído" as Concluido

    [*] --> Agendado: definir lembrete
    Agendado --> Vencido: chegou a hora ou o dia
    Vencido --> Alerta: timer de 20 s, login, desbloqueio ou wake
    Alerta --> Agendado: Adiar
    Alerta --> Dispensado: OK ou fechar a janela
    Dispensado --> Alerta: próxima oportunidade
    Alerta --> Concluido: Concluir
    Dispensado --> Concluido: concluir o item
    Concluido --> [*]
```

A janela de alerta lista os lembretes vencidos com **Abrir**, **Adiar**
(10 min / 1 h / 3 h / amanhã 09:00), **Concluir** e **OK**. OK (ou fechar a
janela) só esconde até a próxima oportunidade: enquanto a tarefa não for concluída
ou o lembrete removido, ele volta a cada login, desbloqueio, wake ou abertura do
app. Um item com prazo vencido aparece como **atrasado** (vermelho, com "há quanto
tempo") mesmo depois de dispensar o alerta.

Para o lembrete "só o dia" funcionar no login, ative **Iniciar com o login**.

### Anexos

Na tela de detalhe: seletor de arquivos, arrastar do Finder (ou imagens de
qualquer app) ou colar (<kbd>⌘V</kbd>) uma imagem. O arquivo é **copiado** para a
pasta de anexos do app; o original não é tocado. Duplo clique abre com o app
padrão; o menu de contexto mostra no Finder ou remove a cópia.

## Dados e privacidade

O KTaskList **não acessa a rede, não coleta telemetria e não pede permissões**.
A política completa está em [docs/privacidade.md](docs/privacidade.md).

```mermaid
flowchart LR
    voce(["Você"]) --> app["KTaskList"]
    app --> json[("tasks.json")]
    app --> bkp[("tasks.backup.json")]
    app --> anexos[("Attachments/")]
    app --> prefs[("Preferências")]
    app x--x nuvem["Internet · nuvem · telemetria"]

    subgraph mac["Somente no seu Mac"]
        json
        bkp
        anexos
        prefs
    end

    style nuvem stroke:#d33,stroke-dasharray: 5 4,color:#d33
```

Tudo fica na pasta de dados do app:

| Como você instalou | Pasta de dados |
|---|---|
| Releases do GitHub ou compilado do código | `~/Library/Application Support/KTaskList/` |
| Mac App Store (App Sandbox) | `~/Library/Containers/br.com.khori.ktasklist/Data/Library/Application Support/KTaskList/` |

O menu ⋯ → **Mostrar pasta de dados** abre a pasta certa no Finder. Conteúdo:

| Arquivo | Conteúdo |
|---|---|
| `tasks.json` | Árvore completa de itens (`subtasks` recursivo), gravada de forma atômica com debounce de 300 ms |
| `tasks.backup.json` | Cópia do último arquivo carregado com sucesso, feita a cada abertura |
| `Attachments/` | Cópias dos anexos, nomeadas `<uuid>.<extensão>` |

Preferências (limite de níveis, visão, zoom, filtros, nós recolhidos) ficam em
`UserDefaults` (`defaults read br.com.khori.ktasklist`).

O formato do JSON está documentado em
[docs/formato-de-dados.md](docs/formato-de-dados.md); ele pode ser editado à mão
com o app fechado, ou gerado por outras ferramentas.

Quem usava a versão anterior (pasta `TaskList` contendo um `tasks.json`) é
migrado automaticamente na primeira abertura: a pasta é renomeada para `KTaskList`.

### Trazer os dados de outra instalação

A versão da Mac App Store roda em sandbox e não enxerga sozinha a pasta da versão
das Releases. Para trazer seus itens: **Configurações** (<kbd>⌘,</kbd>) → **Dados** →
**Importar de outra pasta…** e escolha a pasta antiga (o painel já abre nela). A
importação só **acrescenta**: itens que já existem são ignorados, os anexos são
copiados e a pasta de origem não é alterada — pode repetir sem duplicar nada.

## Por dentro

Três camadas, sem framework além de SwiftUI/AppKit e **sem dependências
externas**. Detalhes em [docs/arquitetura.md](docs/arquitetura.md).

```mermaid
flowchart TB
    subgraph UI["Interface · SwiftUI + AppKit"]
        direction LR
        menu["MenuBarExtra<br/>painel"]
        win["Janela destacada"]
        views["HomeView · MindMapCanvasView<br/>TaskDetailView · MarkdownEditor"]
        alerta["ReminderAlertView"]
    end

    subgraph APP["Aplicação · estado @MainActor"]
        direction LR
        store["TaskStore<br/>fonte da verdade"]
        settings["AppSettings"]
        sched["ReminderScheduler"]
    end

    subgraph DOM["Domínio · lógica pura e testada"]
        direction LR
        models["Models<br/>TaskItem · Reminder · Attachment"]
        layout["MindMapLayout"]
        md["MarkdownConverter"]
    end

    subgraph DISK["Disco local"]
        direction LR
        json[("tasks.json<br/>tasks.backup.json")]
        att[("Attachments/")]
        ud[("UserDefaults")]
    end

    menu --> views
    win --> views
    views --> store
    views --> settings
    sched --> alerta
    sched --> store
    store --> models
    views --> layout
    views --> md
    store --> json
    store --> att
    settings --> ud
```

```mermaid
sequenceDiagram
    actor U as Você
    participant V as Views (SwiftUI)
    participant S as TaskStore
    participant D as Disco

    U->>V: edita um item
    V->>S: update, move ou commitTitle
    S-->>V: novo estado publicado
    S->>S: debounce de 300 ms
    S->>D: gravação atômica de tasks.json
    Note over S,D: ao sair, flushPendingSave() grava na hora
```

<table>
<tr>
<td width="50%">

```mermaid
pie showData title Linhas de Swift por camada
    "Interface" : 2774
    "Aplicação" : 890
    "Domínio" : 841
    "Testes" : 667
```

</td>
<td width="50%">

```mermaid
pie showData title 39 testes automatizados por suíte
    "Árvore e movimentação" : 16
    "Persistência" : 6
    "Conversor Markdown" : 5
    "Regras de digitação" : 4
    "Layout do mapa" : 4
    "Importação e versão" : 4
```

</td>
</tr>
</table>

## Desenvolvimento

Swift Package puro (sem `.xcodeproj`); compila com `swift build` ou abre no Xcode
via `Package.swift`.

```bash
scripts/check-env.sh             # pré-requisitos
swift build                      # debug
swift test                       # 39 testes XCTest (árvore, movimentação, persistência, layout, Markdown, importação)
swift run KTaskList              # executa o binário debug (ícone aparece na barra de menu)
scripts/build-app.sh             # release + bundle em dist/KTaskList.app
scripts/build-app.sh --install   # idem e copia para /Applications
scripts/build-store.sh --local   # bundle com App Sandbox (ad-hoc) para testar o comportamento da loja
scripts/build-store.sh           # build assinado para a Mac App Store (ver docs/store/)
```

Para testar sem mexer nos seus dados reais:

```bash
KTASKLIST_DATA_DIR=/tmp/ktl KTASKLIST_OPEN_WINDOW=1 swift run KTaskList
```

| Variável | Efeito |
|---|---|
| `KTASKLIST_DATA_DIR=/outra/pasta` | Usa outra pasta de dados (isola testes manuais) |
| `KTASKLIST_OPEN_WINDOW=1` | Abre a janela destacada logo no início |
| `KTASKLIST_OPEN_WINDOW=<uuid>` | Abre direto no detalhe do item indicado |

O ícone (`Resources/AppIcon.icns`) é gerado de `Resources/AppIcon.svg` por
`scripts/gerar-icone.sh`.

<details>
<summary><strong>Estrutura do repositório</strong></summary>

```
Package.swift                 targets KTaskList (executável) e KTaskListTests
Sources/KTaskList/
  KTaskListApp.swift          cenas: MenuBarExtra, Window destacada, Settings; rotas
  Models.swift                TaskItem (árvore), Attachment, Reminder, operações por caminho
  TaskStore.swift             fonte da verdade: persistência JSON, anexos, mover/reordenar
  AppSettings.swift           preferências em UserDefaults
  AppInfo.swift               versão, autoria e links da tela Sobre
  MindMapLayout.swift         layout puro do mapa (posições e conectores)
  MarkdownConverter.swift     Markdown ⇄ NSAttributedString
  ReminderScheduler.swift     disparo de lembretes, janela de alerta, janelas destacadas
  Views/                      HomeView, MindMapCanvasView, TaskCardView, TaskOutlineView,
                              TaskDetailView, MarkdownEditor, AttachmentsSection,
                              ReminderAlertView, SettingsView, AboutView, InlineConfirmation
Tests/KTaskListTests/         XCTest
Resources/                    Info.plist, KTaskList.entitlements (sandbox), AppIcon.svg/.icns
scripts/                      check-env.sh, build-app.sh, build-store.sh, gerar-icone.sh,
                              gerar-graficos-docs.py, gerar-site.py (GitHub Pages)
docs/                         arquitetura, formato de dados, privacidade, loja (store/), en/
```

</details>

## Documentação

| Documento | Para quem | English |
|---|---|---|
| [docs/arquitetura.md](docs/arquitetura.md) | Quem vai alterar o código: camadas, fluxo de dados, decisões e pontos de extensão | [architecture](docs/en/architecture.md) |
| [docs/formato-de-dados.md](docs/formato-de-dados.md) | Quem vai ler/gerar `tasks.json` por fora ou migrar dados | [data format](docs/en/data-format.md) |
| [docs/privacidade.md](docs/privacidade.md) | Política de privacidade | [privacy](docs/en/privacy.md) |
| [docs/store/](docs/store/README.md) | Textos da ficha da loja e checklist de publicação | [listing](docs/store/listing.en-US.md) |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Como abrir issues e PRs, padrão de commits e testes | [contributing](CONTRIBUTING.en.md) |
| [AGENTS.md](AGENTS.md) | Instruções para assistentes de código (build, testes, convenções) | — |
| [CHANGELOG.md](CHANGELOG.md) | Histórico de versões | — |

## Solução de problemas

<details>
<summary><strong>O ícone não aparece na barra de menu</strong></summary>

A barra pode estar cheia (o macOS oculta ícones à esquerda do notch). Feche
outros itens ou use a janela destacada (`KTASKLIST_OPEN_WINDOW=1`). Confira também
se o processo está rodando: `pgrep -x KTaskList`.

</details>

<details>
<summary><strong>Não consigo digitar no título de um sub-item novo</strong></summary>

O app é "accessory" (sem Dock) e, em alguns macOS, o painel da barra de menu não
ativava o app; o campo agora força a ativação e insiste no foco. Se ainda
ocorrer, clique uma vez dentro do campo e abra uma issue informando a versão do
macOS.

</details>

<details>
<summary><strong>"KTaskList não pode ser aberto porque é de um desenvolvedor não identificado"</strong></summary>

O binário das Releases tem assinatura ad-hoc. Clique direito → Abrir, ou compile
localmente com `scripts/build-app.sh --install`.

</details>

<details>
<summary><strong>O app abriu vazio e meus itens sumiram</strong></summary>

O `tasks.json` não pôde ser lido. O arquivo original foi preservado como
`tasks.corrupt-<data>.json` na mesma pasta; há também `tasks.backup.json` (último
arquivo carregado com sucesso). Com o app fechado, corrija o JSON (ou restaure o
backup) renomeando-o para `tasks.json`. O log diz o motivo:

```bash
log show --last 1h --predicate 'subsystem == "br.com.khori.ktasklist"'
```

</details>

<details>
<summary><strong>Lembrete "só o dia" não apareceu no login</strong></summary>

Ative "Iniciar com o login" no menu ⋯; sem o app rodando não há quem dispare o
alerta.

</details>

<details>
<summary><strong>Build falha com erro de versão do Swift</strong></summary>

Exige Swift 5.9+ (Xcode 15+). Rode `scripts/check-env.sh`.

</details>

## Contribuindo

Issues e pull requests são bem-vindos. Leia o [CONTRIBUTING.md](CONTRIBUTING.md):
Conventional Commits em português, `swift test` verde e descrição do
comportamento alterado.

## Sobre, créditos e aviso legal

**KTaskList** foi criado e é mantido por **Marcos Khoriati**.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Marcos%20Khoriati-0a66c2)](https://www.linkedin.com/in/khoriati)
[![GitHub](https://img.shields.io/badge/GitHub-khoriati-181717?logo=github)](https://github.com/khoriati)
[![Site](https://img.shields.io/badge/site-khori.com.br-6366f1)](https://khori.com.br)

| | |
|---|---|
| Autor | Marcos Khoriati — [linkedin.com/in/khoriati](https://www.linkedin.com/in/khoriati) |
| Código-fonte | <https://github.com/khoriati/KTaskList> |
| Suporte | [khoriati.github.io/KTaskList/suporte](https://khoriati.github.io/KTaskList/suporte/) · [issues no GitHub](https://github.com/khoriati/KTaskList/issues) |
| Site | <https://khori.com.br> |
| Tecnologias | Swift, SwiftUI e AppKit — sem bibliotecas de terceiros |

**Aviso legal.** O KTaskList é um projeto independente, gratuito e de código
aberto, distribuído "no estado em que se encontra", **sem garantia de qualquer
tipo**, expressa ou implícita, nos termos da [licença MIT](LICENSE). O autor não
se responsabiliza por perda de dados ou por qualquer dano decorrente do uso;
mantenha backups da pasta de dados. O projeto não é afiliado, patrocinado nem
endossado pela Apple Inc. Apple, Mac e macOS são marcas registradas da Apple Inc.

## Licença

[MIT](LICENSE) © 2026 Marcos Khoriati.
