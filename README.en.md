<div align="center">

[Português (Brasil)](README.md) · **English**

<img src="docs/assets/hero-en.svg" alt="KTaskList — your tasks as a mind map, right in the Mac menu bar" width="100%">

<br><br>

[![MIT License](https://img.shields.io/badge/license-MIT-22c55e)](LICENSE)
[![Price: free](https://img.shields.io/badge/price-free-22c55e)](#free-and-open-source)
[![Open source](https://img.shields.io/badge/open-source-6366f1?logo=github)](https://github.com/khoriati/KTaskList)
[![macOS 14+](https://img.shields.io/badge/macOS-14%2B-0f172a?logo=apple)](#installation)
[![Swift 5.9+](https://img.shields.io/badge/Swift-5.9%2B-f05138?logo=swift&logoColor=white)](Package.swift)
[![CI](https://github.com/khoriati/KTaskList/actions/workflows/ci.yml/badge.svg)](https://github.com/khoriati/KTaskList/actions/workflows/ci.yml)
[![Latest release](https://img.shields.io/github/v/release/khoriati/KTaskList?label=release)](https://github.com/khoriati/KTaskList/releases/latest)

**[Download](https://github.com/khoriati/KTaskList/releases/latest)** ·
**[Source code](https://github.com/khoriati/KTaskList)** ·
**[Website](https://khoriati.github.io/KTaskList/en/)** ·
**[Privacy](https://khoriati.github.io/KTaskList/en/privacy/)** ·
**[Support](https://khoriati.github.io/KTaskList/en/support/)**

</div>

---

**KTaskList** is a native task manager for **macOS 14+** that lives in the
**menu bar** and lays your items out as a **mind map**. Every item, at any level,
has Markdown notes, a reminder, attachments and sub-items. No account, no cloud,
no special permissions: your data stays in a readable JSON file in your user
folder.

## Free and open source

> [!NOTE]
> KTaskList is **100% free** — no ads, no in-app purchases, no subscription — and
> **open source** under the [MIT License](LICENSE).
> All the code lives at **<https://github.com/khoriati/KTaskList>**: read it, audit
> it, build it, change it and redistribute it as you like.

<img src="docs/assets/numeros-en.svg" alt="KTaskList by the numbers: $0, 0 accounts, 0 network requests, 0 permissions, 0 external dependencies, 39 automated tests" width="100%">

## Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
  - [Mind map](#mind-map)
  - [Keyboard shortcuts](#keyboard-shortcuts)
  - [Markdown notes](#markdown-notes)
  - [Reminders](#reminders)
  - [Attachments](#attachments)
- [Data and privacy](#data-and-privacy)
- [Under the hood](#under-the-hood)
- [Development](#development)
- [Documentation](#documentation)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [About, credits and disclaimer](#about-credits-and-disclaimer)
- [License](#license)

## Features

<img src="docs/assets/recursos-en.svg" alt="Features: mind map, Markdown notes, reminders, attachments, menu bar and local-first" width="100%">

<p align="center">
  <img src="docs/store/screenshots/01-mapa.png" alt="KTaskList mind map with a project, sub-items, reminders and an overdue item" width="88%"><br>
  <sub>Actual app screen: the mind map in the detached window (interface in Portuguese).</sub>
</p>

```mermaid
mindmap
  root((KTaskList))
    Organize
      Mind map
      Outline list
      Drag and drop
      Configurable depth
    Detail
      Markdown notes
      Attachments
      Sub-item progress
    Remember
      Exact time
      Day only
      Snooze and complete
      Overdue warning
    Find
      Pending
      Completed
      Overdue
    Trust
      Local JSON file
      Automatic backup
      No network and no account
      Open source
```

> [!NOTE]
> The app's interface is currently in **Portuguese (Brazil)**. Labels quoted below
> appear in Portuguese in the app, with the English meaning alongside.
> Localization contributions are welcome.

- **Menu bar**: an icon with the pending counter; one click opens the panel. The
  icon turns into a bell while a reminder alert is open.
- **Mind map** (default view): roots on the left, sub-items to the right,
  connectors colored per tree. Drag and drop moves whole subtrees, reorders
  siblings and promotes items to root. Collapse/expand per node, zoom from 50%
  to 160%.
- **List (outline)**: an alternative view showing every level.
- **Quick filters**: Pending, Completed and Overdue, with counters. Ancestors of
  the filtered items are kept so the path stays visible.
- **Item detail**: title, notes, reminder, attachments, sub-items with a progress
  bar, ancestor breadcrumb and deletion.
- **Markdown notes** with a WYSIWYG editor (headings, emphasis, code, lists,
  quotes, links) and automatic input rules.
- **Reminders** with an exact time or "day only", shown in the app's own window
  (it does not use system notifications, so it asks for no permission).
- **Attachments** via file picker, drag and drop, or paste (images).
- **Detached window**: the same content in a regular, resizable window.
- **Configurable sub-level limit** (default 3) and **launch at login**.
- **About screen** (⋯ menu → Sobre o KTaskList): version, license, links to the
  source code, privacy policy and credits.
- **Local-first**: a single readable `tasks.json`, with automatic backup.

### Anatomy of the interface

```mermaid
flowchart LR
    menu["Menu bar<br/>☑ 7 pending"]
    menu -- click --> popover

    subgraph popover["Panel (or detached window)"]
        direction TB
        toolbar["New root item… (+) · ⋯<br/>Filters: Pending 7 · Completed 3 · Overdue 1<br/>View: Map | List"]
        toolbar --> mapa

        subgraph mapa["Mind map"]
            direction LR
            px["Project X<br/>📎 2 · ⏰"] --> lr["Gather requirements ✓"] --> ec["Interview the client"]
            px --> pt["Prototype the screen<br/>2 d late"]
            casa["Home"] --> pc["Pay bills"]
        end

        mapa --> rodape["1 overdue · zoom − 100% +"]
    end

    style pt stroke:#d33,stroke-width:2px
    style lr stroke-dasharray: 4 3,opacity:0.6
```

## Installation

| Requirement | Value |
|---|---|
| System | macOS 14 (Sonoma) or later |
| Processor | Apple Silicon (arm64) for the published binary; Intel when building from source |
| Interface language | Portuguese (Brazil) |
| Price | Free |

> [!IMPORTANT]
> Publication on the **Mac App Store** is being prepared. Until then, the official
> channel is [GitHub Releases](https://github.com/khoriati/KTaskList/releases/latest).

### Download the binary

1. Download `KTaskList-<version>-arm64.zip` from the
   [Releases](https://github.com/khoriati/KTaskList/releases/latest) page.
2. Unzip it and move `KTaskList.app` to `/Applications`.
3. On first launch Gatekeeper warns that the app is from an unidentified
   developer (the Releases binary is ad-hoc signed, without an Apple
   certificate). Right-click `KTaskList.app` → **Open** → **Open**, or remove the
   quarantine attribute in Terminal:

   ```bash
   xattr -dr com.apple.quarantine /Applications/KTaskList.app
   ```

Each release ships the `.sha256` of the zip; verify it with `shasum -a 256 -c`.

### Build from source

Requires the **Xcode Command Line Tools** (or Xcode 15+). On Intel Macs this is
the only option.

```bash
xcode-select --install                 # once, if you don't have the tools yet
git clone https://github.com/khoriati/KTaskList.git
cd KTaskList
scripts/check-env.sh                   # checks macOS, Swift and codesign
scripts/build-app.sh --install         # release build, copied to /Applications
open /Applications/KTaskList.app
```

The app does not show up in the Dock (`LSUIElement`): look for the ☑ icon in the
menu bar.

To launch at login, use the ⋯ menu → **Iniciar com o login** (*Launch at login*;
it uses `SMAppService`, no manual login items).

## Usage

### Mind map

| Action | How |
|---|---|
| Create a root item | "Novo item raiz…" (*New root item*) field at the top, Enter or the + button |
| Create a sub-item | Hover the card → **+** button; or select it and press Tab |
| Create a sibling | Select and press Enter; or use the context menu |
| Edit the title inline | Enter confirms, Esc cancels; losing focus confirms |
| Open the detail | Double-click; or select and press **O** |
| Complete / reopen | ○ button on the card; or select and press Space |
| Collapse / expand | Button on the right side of the card (shows how many items are hidden) |
| Move into another item | Drag the card and drop it on the **center** of the target |
| Reorder / change parent | Drag and drop on the **top or bottom edge** of another card |
| Make it a root | Drag and drop on the map background |
| Move without dragging | Context menu → Mover para… / Mover para cima / para baixo (*Move to… / up / down*) |
| Zoom | − / + controls in the footer |

Colors during the drag show whether the drop is valid. Dropping an item into
itself or beyond the level limit is refused with a notice.

### Keyboard shortcuts

With a card selected on the map:

| Key | Action |
|---|---|
| <kbd>Tab</kbd> | New sub-item |
| <kbd>Enter</kbd> | New sibling |
| <kbd>Space</kbd> | Complete / reopen |
| <kbd>O</kbd> | Open the detail |
| <kbd>⌫</kbd> / <kbd>Delete</kbd> | Delete (asks for confirmation) |
| <kbd>Esc</kbd> | Clear the selection |

In the notes editor: <kbd>⌘B</kbd> bold, <kbd>⌘I</kbd> italic, <kbd>⌘E</kbd>
inline code, <kbd>⌘⇧X</kbd> strikethrough. Settings: <kbd>⌘,</kbd> (or the ⋯ menu).

### Markdown notes

Text is **stored as Markdown** in the JSON and **edited already rendered**.
Pasting Markdown text converts it on the spot. Input rules:

| Type at the start of a line | Result |
|---|---|
| `# `, `## `, `### ` | Heading 1, 2, 3 |
| `- ` or `* ` | Bulleted list |
| `1. ` | Numbered list |
| `> ` | Quote |
| ```` ``` ```` | Code block (Enter on an empty line leaves the block) |
| `**text**`, `*text*`, `` `text` ``, `~~text~~` | Applies the style when the marker is closed |

Enter on an empty list item ends the list. The supported subset is described in
[docs/en/architecture.md](docs/en/architecture.md#notes-editor-wysiwyg-markdown).

### Reminders

Each item can have a reminder, set on the detail screen:

- **With a time**: the alert opens at the exact date/time (checked every 20 s).
  Reminders missed while the Mac was asleep show up on wake or unlock.
- **Day only**: the alert opens when you log in, unlock the screen, the Mac wakes
  or the app is opened on that day (or later, if missed).

```mermaid
stateDiagram-v2
    state "Scheduled" as Agendado
    state "Due" as Vencido
    state "Alert open" as Alerta
    state "Dismissed" as Dispensado
    state "Completed" as Concluido

    [*] --> Agendado: set a reminder
    Agendado --> Vencido: the time or the day arrives
    Vencido --> Alerta: 20 s timer, login, unlock or wake
    Alerta --> Agendado: Snooze
    Alerta --> Dispensado: OK or close the window
    Dispensado --> Alerta: next opportunity
    Alerta --> Concluido: Complete
    Dispensado --> Concluido: complete the item
    Concluido --> [*]
```

The alert window lists due reminders with **Abrir** (*Open*), **Adiar**
(*Snooze*: 10 min / 1 h / 3 h / tomorrow 09:00), **Concluir** (*Complete*) and
**OK**. OK (or closing the window) only hides it until the next opportunity: as
long as the task is not completed or the reminder removed, it comes back on every
login, unlock, wake or app launch. An item past its deadline is shown as
**overdue** (red, with "how long ago") even after the alert is dismissed.

For "day only" reminders to work at login, turn on **Iniciar com o login**
(*Launch at login*).

### Attachments

On the detail screen: file picker, drag from Finder (or images from any app), or
paste (<kbd>⌘V</kbd>) an image. The file is **copied** into the app's attachments
folder; the original is untouched. Double-click opens it with the default app;
the context menu reveals it in Finder or removes the copy.

## Data and privacy

KTaskList **does not access the network, collects no telemetry and asks for no
permissions**. The full policy is in [docs/en/privacy.md](docs/en/privacy.md).

```mermaid
flowchart LR
    voce(["You"]) --> app["KTaskList"]
    app --> json[("tasks.json")]
    app --> bkp[("tasks.backup.json")]
    app --> anexos[("Attachments/")]
    app --> prefs[("Preferences")]
    app x--x nuvem["Internet · cloud · telemetry"]

    subgraph mac["Only on your Mac"]
        json
        bkp
        anexos
        prefs
    end

    style nuvem stroke:#d33,stroke-dasharray: 5 4,color:#d33
```

Everything lives in the app's data folder:

| How you installed it | Data folder |
|---|---|
| GitHub Releases or built from source | `~/Library/Application Support/KTaskList/` |
| Mac App Store (App Sandbox) | `~/Library/Containers/br.com.khori.ktasklist/Data/Library/Application Support/KTaskList/` |

The ⋯ menu → **Mostrar pasta de dados** (*Show data folder*) opens the right one in
Finder. Contents:

| File | Contents |
|---|---|
| `tasks.json` | The full item tree (recursive `subtasks`), written atomically with a 300 ms debounce |
| `tasks.backup.json` | A copy of the last file loaded successfully, made on every launch |
| `Attachments/` | Copies of the attachments, named `<uuid>.<extension>` |

Preferences (level limit, view, zoom, filters, collapsed nodes) are stored in
`UserDefaults` (`defaults read br.com.khori.ktasklist`).

The JSON format is documented in
[docs/en/data-format.md](docs/en/data-format.md); it can be edited by hand with
the app closed, or generated by other tools.

If you used the previous version (a `TaskList` folder containing a `tasks.json`),
you are migrated automatically on first launch: the folder is renamed to
`KTaskList`.

### Bringing data over from another install

The Mac App Store version runs sandboxed and cannot see the Releases version's
folder by itself. To bring your items over: **Settings** (<kbd>⌘,</kbd>) → **Dados**
→ **Importar de outra pasta…** (*Import from another folder*) and pick the old
folder (the panel opens there). Import only **adds**: items that already exist are
skipped, attachments are copied and the source folder is left untouched — you can
repeat it without duplicating anything.

## Under the hood

Three layers, no framework beyond SwiftUI/AppKit and **no external
dependencies**. Details in [docs/en/architecture.md](docs/en/architecture.md).

```mermaid
flowchart TB
    subgraph UI["Interface · SwiftUI + AppKit"]
        direction LR
        menu["MenuBarExtra<br/>panel"]
        win["Detached window"]
        views["HomeView · MindMapCanvasView<br/>TaskDetailView · MarkdownEditor"]
        alerta["ReminderAlertView"]
    end

    subgraph APP["Application · @MainActor state"]
        direction LR
        store["TaskStore<br/>source of truth"]
        settings["AppSettings"]
        sched["ReminderScheduler"]
    end

    subgraph DOM["Domain · pure, tested logic"]
        direction LR
        models["Models<br/>TaskItem · Reminder · Attachment"]
        layout["MindMapLayout"]
        md["MarkdownConverter"]
    end

    subgraph DISK["Local disk"]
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
    actor U as You
    participant V as Views (SwiftUI)
    participant S as TaskStore
    participant D as Disk

    U->>V: edits an item
    V->>S: update, move or commitTitle
    S-->>V: new state published
    S->>S: 300 ms debounce
    S->>D: atomic write of tasks.json
    Note over S,D: on quit, flushPendingSave() writes immediately
```

<table>
<tr>
<td width="50%">

```mermaid
pie showData title Lines of Swift per layer
    "Interface" : 2774
    "Application" : 890
    "Domain" : 841
    "Tests" : 667
```

</td>
<td width="50%">

```mermaid
pie showData title 39 automated tests per suite
    "Tree and moves" : 16
    "Persistence" : 6
    "Markdown converter" : 5
    "Input rules" : 4
    "Map layout" : 4
    "Import and version" : 4
```

</td>
</tr>
</table>

## Development

A plain Swift Package (no `.xcodeproj`); build it with `swift build` or open it in
Xcode through `Package.swift`.

```bash
scripts/check-env.sh             # prerequisites
swift build                      # debug
swift test                       # 39 XCTest tests (tree, moves, persistence, layout, Markdown, import)
swift run KTaskList              # runs the debug binary (icon shows up in the menu bar)
scripts/build-app.sh             # release + bundle at dist/KTaskList.app
scripts/build-app.sh --install   # same, and copies it to /Applications
scripts/build-store.sh --local   # App Sandbox bundle (ad-hoc) to test store behavior
scripts/build-store.sh           # signed build for the Mac App Store (see docs/store/)
```

To try it without touching your real data:

```bash
KTASKLIST_DATA_DIR=/tmp/ktl KTASKLIST_OPEN_WINDOW=1 swift run KTaskList
```

| Variable | Effect |
|---|---|
| `KTASKLIST_DATA_DIR=/another/folder` | Uses another data folder (isolates manual tests) |
| `KTASKLIST_OPEN_WINDOW=1` | Opens the detached window at startup |
| `KTASKLIST_OPEN_WINDOW=<uuid>` | Opens straight into that item's detail |

The icon (`Resources/AppIcon.icns`) is generated from `Resources/AppIcon.svg` by
`scripts/gerar-icone.sh`.

<details>
<summary><strong>Repository layout</strong></summary>

```
Package.swift                 targets KTaskList (executable) and KTaskListTests
Sources/KTaskList/
  KTaskListApp.swift          scenes: MenuBarExtra, detached Window, Settings; routes
  Models.swift                TaskItem (tree), Attachment, Reminder, path operations
  TaskStore.swift             source of truth: JSON persistence, attachments, move/reorder
  AppSettings.swift           preferences in UserDefaults
  AppInfo.swift               version, authorship and links for the About screen
  MindMapLayout.swift         pure map layout (positions and connectors)
  MarkdownConverter.swift     Markdown ⇄ NSAttributedString
  ReminderScheduler.swift     reminder firing, alert window, detached windows
  Views/                      HomeView, MindMapCanvasView, TaskCardView, TaskOutlineView,
                              TaskDetailView, MarkdownEditor, AttachmentsSection,
                              ReminderAlertView, SettingsView, AboutView, InlineConfirmation
Tests/KTaskListTests/         XCTest
Resources/                    Info.plist, KTaskList.entitlements (sandbox), AppIcon.svg/.icns
scripts/                      check-env.sh, build-app.sh, build-store.sh, gerar-icone.sh,
                              gerar-graficos-docs.py, gerar-site.py (GitHub Pages)
docs/                         architecture, data format, privacy, store listing (store/), en/
```

</details>

## Documentation

| Document | Audience | Português |
|---|---|---|
| [docs/en/architecture.md](docs/en/architecture.md) | Anyone changing the code: layers, data flow, decisions and extension points | [arquitetura](docs/arquitetura.md) |
| [docs/en/data-format.md](docs/en/data-format.md) | Anyone reading/generating `tasks.json` externally or migrating data | [formato de dados](docs/formato-de-dados.md) |
| [docs/en/privacy.md](docs/en/privacy.md) | Privacy policy | [privacidade](docs/privacidade.md) |
| [docs/store/listing.en-US.md](docs/store/listing.en-US.md) | Store listing copy | [ficha pt-BR](docs/store/listing.pt-BR.md) |
| [CONTRIBUTING.en.md](CONTRIBUTING.en.md) | How to open issues and PRs, commit standard and tests | [contribuindo](CONTRIBUTING.md) |
| [AGENTS.md](AGENTS.md) | Instructions for coding assistants (build, tests, conventions) — Portuguese only | — |
| [CHANGELOG.md](CHANGELOG.md) | Version history — Portuguese only | — |

## Troubleshooting

<details>
<summary><strong>The icon does not show up in the menu bar</strong></summary>

The bar may be full (macOS hides icons to the left of the notch). Close other
items or use the detached window (`KTASKLIST_OPEN_WINDOW=1`). Also check that the
process is running: `pgrep -x KTaskList`.

</details>

<details>
<summary><strong>I can't type in the title of a new sub-item</strong></summary>

The app is an "accessory" (no Dock icon) and, on some macOS versions, the menu
bar panel did not activate the app; the field now forces activation and retries
focus. If it still happens, click once inside the field and open an issue stating
your macOS version.

</details>

<details>
<summary><strong>"KTaskList can't be opened because it is from an unidentified developer"</strong></summary>

The Releases binary is ad-hoc signed. Right-click → Open, or build locally with
`scripts/build-app.sh --install`.

</details>

<details>
<summary><strong>The app opened empty and my items are gone</strong></summary>

`tasks.json` could not be read. The original file was preserved as
`tasks.corrupt-<date>.json` in the same folder; there is also `tasks.backup.json`
(the last file loaded successfully). With the app closed, fix the JSON (or
restore the backup) by renaming it to `tasks.json`. The log tells you why:

```bash
log show --last 1h --predicate 'subsystem == "br.com.khori.ktasklist"'
```

</details>

<details>
<summary><strong>A "day only" reminder did not show up at login</strong></summary>

Turn on "Iniciar com o login" (*Launch at login*) in the ⋯ menu; without the app
running there is nothing to fire the alert.

</details>

<details>
<summary><strong>The build fails with a Swift version error</strong></summary>

Swift 5.9+ (Xcode 15+) is required. Run `scripts/check-env.sh`.

</details>

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.en.md](CONTRIBUTING.en.md):
Conventional Commits in Portuguese, green `swift test` and a description of the
behavior you changed.

## About, credits and disclaimer

**KTaskList** was created and is maintained by **Marcos Khoriati**.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Marcos%20Khoriati-0a66c2)](https://www.linkedin.com/in/khoriati)
[![GitHub](https://img.shields.io/badge/GitHub-khoriati-181717?logo=github)](https://github.com/khoriati)
[![Website](https://img.shields.io/badge/website-khori.com.br-6366f1)](https://khori.com.br)

| | |
|---|---|
| Author | Marcos Khoriati — [linkedin.com/in/khoriati](https://www.linkedin.com/in/khoriati) |
| Source code | <https://github.com/khoriati/KTaskList> |
| Support | [khoriati.github.io/KTaskList/en/support](https://khoriati.github.io/KTaskList/en/support/) · [GitHub Issues](https://github.com/khoriati/KTaskList/issues) |
| Website | <https://khori.com.br> |
| Technology | Swift, SwiftUI and AppKit — no third-party libraries |

**Disclaimer.** KTaskList is an independent, free and open-source project,
provided "as is", **without warranty of any kind**, express or implied, under the
terms of the [MIT License](LICENSE). The author is not liable for data loss or
for any damage arising from its use; keep backups of the data folder. The project
is not affiliated with, sponsored by or endorsed by Apple Inc. Apple, Mac and
macOS are trademarks of Apple Inc.

## License

[MIT](LICENSE) © 2026 Marcos Khoriati.
