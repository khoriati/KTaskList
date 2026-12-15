# KTaskList architecture

[Português (Brasil)](../arquitetura.md) · **English**

This document describes how the app is organized, how data flows through it and
which design decisions hold the code together. Read it before changing any module.

## Overview

```mermaid
flowchart TB
    subgraph CENAS["Scenes · KTaskListApp"]
        direction LR
        menu["MenuBarExtra(.window)"]
        win["Window 'Tarefas'<br/>(detached)"]
        cfg["Settings"]
        root["RootView<br/>NavigationStack[Route] → HomeView → TaskDetailView"]
        menu --> root
        win --> root
    end

    subgraph ESTADO["State · @EnvironmentObject, @MainActor"]
        direction LR
        store["TaskStore<br/>source of truth<br/>[TaskItem] + attachments"]
        settings["AppSettings<br/>preferences"]
        sched["ReminderScheduler<br/>timer + session events"]
    end

    subgraph PURO["Pure logic · no UI, tested"]
        direction LR
        models["Models.swift"]
        layout["MindMapLayout.swift"]
        md["MarkdownConverter.swift"]
    end

    root --> store
    root --> settings
    cfg --> settings
    sched --> store
    sched --> janelas["ReminderAlertWindow<br/>DetachedWindows · TaskWindows"]
    store --> models
    root --> layout
    root --> md
    store -- "atomic JSON" --> disco[("~/Library/Application Support/KTaskList/<br/>tasks.json · tasks.backup.json · Attachments/")]
    settings --> ud[("UserDefaults")]
```

Three layers, with no framework beyond SwiftUI/AppKit:

| Layer | Files | Rule |
|---|---|---|
| **Domain** (pure) | `Models.swift`, `MindMapLayout.swift`, `MarkdownConverter.swift` | No global state, no AppKit beyond `NSAttributedString`/`NSFont`; everything testable with XCTest. |
| **Application / state** | `TaskStore.swift`, `AppSettings.swift`, `ReminderScheduler.swift` | `@MainActor` `ObservableObject`s. Every data mutation goes through here. |
| **Interface** | `KTaskListApp.swift`, `Views/*` | SwiftUI; AppKit where SwiftUI does not reach (NSTextView, alert windows, drag and drop). Never mutates `TaskItem` directly. |

## Data model

`TaskItem` is a recursive tree (`subtasks: [TaskItem]`). The same struct serves
every level: a root and a sub-item differ only by position. Operations by **index
path** (`[Int]`) on `Array<TaskItem>` (`indexPath(of:)`, `subscript(path:)`,
`remove(atPath:)`) locate, change and remove at any depth without references or
class identity. Everything is a `struct`/`Codable`/`Hashable`, which makes
SwiftUI's state diffing cheap and the JSON trivial.

`Reminder` distinguishes two instants:

- `fireDate`: when the **alert** fires (exact time or start of the day).
- `deadline`: when the item starts counting as **overdue** (exact time or end of the day).

`acknowledgedAt` records that the alert was dismissed; it does not change lateness.

`Attachment` holds metadata only; the file lives at `Attachments/<uuid>.<ext>`.

JSON details in [data-format.md](data-format.md).

```mermaid
classDiagram
    class TaskItem {
        UUID id
        String title
        String notes
        Bool isDone
        Date createdAt
    }
    class Reminder {
        Date date
        Bool hasTime
        Date acknowledgedAt
        fireDate()
        deadline()
    }
    class Attachment {
        UUID id
        String fileName
        String displayName
        Date createdAt
    }
    TaskItem "1" *-- "0..*" TaskItem : subtasks
    TaskItem "1" *-- "0..1" Reminder : reminder
    TaskItem "1" *-- "0..*" Attachment : attachments
```

## TaskStore: the source of truth

```mermaid
sequenceDiagram
    participant V as Views
    participant S as TaskStore
    participant D as Disk

    Note over S,D: init → load() reads tasks.json and writes tasks.backup.json
    V->>S: update, move, commitTitle…
    S-->>V: tasks published (new state)
    S->>S: scheduleSave() · 300 ms debounce
    S->>D: save() · atomic write
    Note over S,D: willTerminate → flushPendingSave()
```

- `@Published var tasks: [TaskItem]` is the state. Any `didSet` (outside the
  initial load) schedules a write with a **300 ms debounce** (`scheduleSave`);
  `save()` writes with `.atomic` (temporary file + rename, never a half-written
  JSON). `flushPendingSave()` writes immediately and is called on
  `NSApplication.willTerminateNotification`, so Quit/logout never loses the last
  change.
- `load()` reads once in `init`; if decoding succeeds, it writes
  `tasks.backup.json` before exposing the data. If it fails, it copies the file
  to `tasks.corrupt-<date>.json`, sets `loadFailed`, logs the reason and starts
  empty. Decoding is tolerant: only `title`, `fileName`/`displayName` and `date`
  are required (manual `init(from:)` in `Models.swift`).
- Inline-editing drafts live in `draftIDs`. Only they are removed when an empty
  title is confirmed; a real item whose title is erased keeps the previous one
  (in the detail screen, `TaskDetailView` restores it on focus loss).
- Query API: `find`, `depth(of:)`, `ancestors(of:)`, `parentID(of:)`,
  `canAddChild(to:)`, `binding(for:)` (lets the detail screen edit in place).
- Mutation API: `update(_:_:)` (mutation by id at any level), `addTask`,
  `addSubtask`, `insertDraft`/`commitTitle`/`discardDraft` (inline editing),
  `deleteTask`, `toggleDone`, `clearCompleted`.
- Moving: `canMove(_:toParent:)` and `canMove(_:besides:)` return a `MoveCheck`
  (`.ok`, `.sameParent`, `.intoItself`, `.tooDeep`, `.notFound`) that views use to
  color the drop target **before** the drop; `move(_:toParent:)`,
  `move(_:besides:after:)` and `shift(_:by:)` execute. The level limit considers
  the **height of the moved subtree** (`subtreeHeight`), not just the item.
- Attachments: `importFile(from:)` copies the file into the attachments folder as
  `<uuid>.<ext>`; `importData` writes bytes (pasted image); `deleteFile` removes
  the copy. `deleteTask` deletes the attachments of the whole removed subtree and
  clears the collapsed ids in `AppSettings`.
- Data folder: `KTASKLIST_DATA_DIR` or the `baseDirectory` parameter of `init`
  (used by tests). If the new folder does not exist and the old `TaskList/`
  contains a `tasks.json`, it is renamed to `KTaskList/` (checking for
  `tasks.json` avoids moving another app's folder with the same name).
- Import: `importTasks(fromFolder:)` appends the trees of another data folder (a
  `tasks.json` and `Attachments/`), skipping those with any `id` that already
  exists and copying the attachments; it never replaces or deletes. It is the
  migration path for the sandboxed build, which can only read the old folder
  after the user picks it in the panel (Settings → Dados).
- `fileURL(for:)` uses only the last component of `fileName`: a JSON edited
  externally cannot point to (or delete) anything outside `Attachments/`.

## AppSettings

Preferences in `UserDefaults`, each `@Published` with a `didSet` writing the
matching key. `maxSubLevels` and `mapZoom` are **clamped** in `didSet` (an
out-of-range value is corrected and rewritten). `collapsedIDs` stores the
collapsed map nodes. `matchesFilter(_:)` holds the quick-filter rule.

## Mind map

`MindMapLayout.compute(roots:metrics:collapsed:)` is a **pure function**: it
takes the already-filtered forest and returns `nodes` (frame, depth, root index,
whether it is collapsed and how many descendants it hides) and `edges` (source
and target points of the connectors). Rules:

- Columns by depth; each parent is vertically centered on its children.
- Trees (roots) are stacked; the color comes from `MindMapPalette.color(for: rootIndex)`.
- A collapsed node takes one row and reports `hiddenDescendants`.

`MindMapCanvasView` renders the result in a `ZStack` inside a two-direction
`ScrollView`, applies `scaleEffect` for zoom and handles selection, hover,
keyboard (`onKeyPress`) and drag and drop. `TaskCardView` is the individual card:
complete, + (sub-item) and collapse buttons, drop zones (`CardDropZone`:
before / child / after, by the cursor's vertical position) and the
`InlineTitleEditor`.

### Drag and drop

The drag carries only the item's **UUID** as text (`NSItemProvider`). On drop,
`handleDrop` resolves the target (`.root` or `.card(id, zone)`) and calls the
store, which validates again. Visual validation during the drag uses `dropCheck`
with `draggingID` held in view state.

### Inline editing and focus

The card enters editing mode when `editingID == id` **or** the item is in
`store.draftIDs` (a draft just created by `insertDraft`). `InlineTitleEditor`
requests focus in several short attempts (0, 40, 120, 300 and 600 ms) because the
`NSTextField` may enter the hierarchy one cycle after the card, and it activates
the app (`NSApp.activate`) because the menu bar panel of an `LSUIElement` app does
not. Losing focus only confirms the title **if the field has already had
focus**; a failed attempt therefore never wipes the draft. `select()` does not
return focus to the canvas while editing is in progress.

## Notes editor (WYSIWYG Markdown)

The notes model is **Markdown** (`TaskItem.notes`). The editor
(`MarkdownEditor.swift`) is an `NSTextView` inside an `NSViewRepresentable`:

- On load or paste, `MarkdownConverter.attributedString(fromMarkdown:)` produces
  an `NSAttributedString` whose paragraphs carry the `.mdBlock` attribute
  (`MarkdownBlock`: p, h1–h3, quote, code) and whose inline code runs carry
  `.mdCode`. Bold/italic come from font traits; strikethrough and links, from the
  standard attributes.
- On every change, `MarkdownConverter.markdown(from:)` serializes back. The
  round-trip tests (`MarkdownConverterTests`) guarantee that the supported subset
  survives conversion.
- `MarkdownInputRule` recognizes line prefixes and inline markers as the user
  types (`MarkdownInputRuleTests`).

Supported subset: headings 1–3, paragraphs, bold, italic, strikethrough, inline
code, code block (no language), bulleted and numbered lists (with nesting), quote
and `[text](url)` links with the `http`, `https` or `mailto` scheme (other schemes
neither open on click nor can be inserted).

**Caution, lossy conversion:** the editor serializes the whole document on every
change. Constructs outside the subset are normalized on the first keystroke:
headings 4–6 become heading 3, `---` becomes text, images keep only their alt
text, tables and HTML become plain text, hard breaks become paragraphs. Notes
generated externally with those constructs should be treated as "read-only"
inside the app. Widening the subset is a welcome contribution (see
[Known limitations](#known-limitations)).

## Reminders

```mermaid
stateDiagram-v2
    state "Scheduled" as Agendado
    state "Due (isDue)" as Vencido
    state "Alert open" as Alerta
    state "Dismissed (acknowledgedAt)" as Dispensado
    state "Item completed" as Concluido

    [*] --> Agendado
    Agendado --> Vencido: fireDate reached
    Vencido --> Alerta: 20 s timer or session opportunity
    Alerta --> Agendado: snooze (always with a time)
    Alerta --> Dispensado: acknowledge
    Dispensado --> Alerta: next opportunity
    Alerta --> Concluido: complete
    Dispensado --> Concluido: complete
    Concluido --> [*]
```

`ReminderScheduler` observes the store and decides when to present alerts:

- A `Timer` every 20 s checks reminders **with a time** (`fireDate <= now`).
- **Day-only** reminders appear only on "opportunities": app launch,
  `NSWorkspace.sessionDidBecomeActiveNotification`, `didWakeNotification`,
  `screensDidWakeNotification` and the distributed notification
  `com.apple.screenIsUnlocked`.
- The `Timer` runs in the run loop's `.common` mode, so it keeps firing with menus
  open or a drag in progress. Observers are removed in `deinit`.
- Presentation is the app's **own window** (`ReminderAlertWindow` +
  `ReminderAlertView`), not `UNUserNotificationCenter`: system notifications
  require a bundle signed by an identified developer and user permission, which
  does not fit an app built locally.
- Dismissing (`acknowledge`) writes `acknowledgedAt`, but the reminder comes back
  on the next opportunity while the item is open. Snoozing (`snooze`) always
  reschedules **with a time**. Completing marks the item done. `presentedIDs`
  drives the bell icon in the menu bar.

## Windows

- `MenuBarExtra(.window)` is the panel. When it appears, it closes detached
  windows and activates the app.
- `Window("Tarefas")` is the detached window, opened by `HomeView.detach()`
  through `openWindow`; opening one closes the panel (`DetachedWindows`).
- `Window("Sobre o KTaskList")` is the About screen (`AboutView`), opened from the
  ⋯ menu and from Settings; its text and links come from `AppInfo`.
- `TaskWindows` opens an item's screen from the alert, which does not live in a
  SwiftUI scene and therefore has no `openWindow`.

## Design decisions (and why not to change them without discussion)

| Decision | Reason |
|---|---|
| Local JSON, one readable file | Portability, trivial backup, manual editing, zero dependencies. SQLite/Core Data would bring migrations and opacity with no gain at this volume. |
| Tree of `struct`s with index paths | Value semantics (simple undo/diff), no reference cycles, free Codable. |
| Own alert window | Works without a developer signature or notification permission. |
| No `.xcodeproj` | `Package.swift` is enough; CI and coding assistants use only `swift build`/`swift test`. |
| `-parse-as-library` on the target | Allows `@main` in an SPM executable without `main.swift`. |
| No external dependencies | Reproducible build on any Mac with the Command Line Tools. |

## Extension points

- **New field on the item**: add it to `TaskItem` with a default value, expose it
  in `TaskDetailView`, document it in `data-format.md` (and its Portuguese pair).
- **New view**: create `Views/MyView.swift` consuming `store.tasks` filtered by
  `settings.matchesFilter`, register it in `AppSettings.ViewMode` and in the
  `HomeView` picker.
- **New filter type**: rule in `AppSettings.matchesFilter`, chip in `HomeView`,
  counter in `TaskStore`.
- **Export/import**: work on the encoded `[TaskItem]`; the encoder used in
  `TaskStore.save()` (ISO 8601, sorted keys) is the reference.
- **Sync**: out of the current scope; if it comes, it must be an adapter on top
  of the JSON, never a replacement for `TaskStore`.

## Known limitations

Points identified in review and not yet addressed; they are good candidates for
contribution:

- **Lossy Markdown** outside the subset (above). A "preserve unknown constructs"
  mode would need an AST instead of paragraph attributes.
- **Modal dialogs in the panel**: inserting a link (`NSAlert`) and the file
  picker (`NSOpenPanel.runModal`) make the menu bar panel lose focus; they work
  well in the detached window. `InlineConfirmation` shows the preferred pattern
  (inline confirmation).
- **Undo** does not cover link insertion nor attributes applied to an empty
  paragraph (direct `textStorage` mutation without `shouldChangeText`).
- **No visual warning** when `loadFailed` is true (only a log entry plus the
  `tasks.corrupt-*` copy). A banner in `HomeView` would solve it.
- **Performance** with thousands of items: counters and layout are recomputed on
  every render and notes are serialized on every keystroke. Fine for personal
  use; a store cache and an editor debounce are the next steps.
- **Scheduler without automated tests**: it depends on `Timer`, session
  notifications and `NSWindow`; injecting `now` and a presentation protocol would
  make `check`/`prune` testable.

## Tests

`Tests/KTaskListTests` covers: tree and paths (`TaskTreeTests`: depth, level
limit, move, reorder, validation, drafts, cascading deletion, filters, lateness,
persistence and backup, drop zones), map layout (`MindMapLayoutTests`), Markdown
(`MarkdownConverterTests`, `MarkdownInputRuleTests`) and persistence
(`PersistenceTests`: missing keys, unreadable file preserved, load without
rewrite, flush, attachment sanitization, drafts × real items) and import
(`ImportTests`: append with attachment copy, repeat without duplicating, invalid
sources, version description). Tests create a
`TaskStore` with a temporary `baseDirectory` and an `AppSettings` with an
isolated `UserDefaults(suiteName:)`, removed in `tearDown`, without touching real
data.
