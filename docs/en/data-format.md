# Data format (`tasks.json`)

[Português (Brasil)](../formato-de-dados.md) · **English**

File: `~/Library/Application Support/KTaskList/tasks.json`
(or `$KTASKLIST_DATA_DIR/tasks.json`; in the Mac App Store version, inside the
container `~/Library/Containers/br.com.khori.ktasklist/Data/`). Encoded by `JSONEncoder` with
`dateEncodingStrategy = .iso8601`, `prettyPrinted` and `sortedKeys`; read by
`JSONDecoder` with `.iso8601`. Atomic write; `tasks.backup.json` is the copy of
the last file loaded successfully.

## Structure

The root is an **array** of items. Each item has the same shape at every level.

```json
[
  {
    "attachments": [
      {
        "createdAt": "2026-10-20T13:05:12Z",
        "displayName": "briefing.pdf",
        "fileName": "6F1C2A3B-9D41-4E7A-8C55-0B2E7D1A9F10.pdf",
        "id": "6F1C2A3B-9D41-4E7A-8C55-0B2E7D1A9F10"
      }
    ],
    "createdAt": "2026-10-20T12:58:40Z",
    "id": "2B7E4C0D-1F3A-4D5E-9A8B-7C6D5E4F3A2B",
    "isDone": false,
    "notes": "## Context\n\nMeeting on **2026-10-24**.\n\n- [ ] send the proposal",
    "reminder": {
      "acknowledgedAt": "2026-10-21T09:00:03Z",
      "date": "2026-10-21T00:00:00Z",
      "hasTime": false
    },
    "subtasks": [
      {
        "attachments": [],
        "createdAt": "2026-10-20T13:00:00Z",
        "id": "9C8B7A6F-5E4D-4C3B-A2F1-0E9D8C7B6A5F",
        "isDone": true,
        "notes": "",
        "subtasks": [],
        "title": "Interview the client"
      }
    ],
    "title": "Gather requirements"
  }
]
```

### `TaskItem`

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | UUID (string) | no | new UUID | Stable identifier; used in routes, collapsed nodes and drag and drop |
| `title` | string | **yes** | — | Title; empty only exists transiently (draft being edited) |
| `notes` | string | no | `""` | Markdown (subset described in [architecture.md](architecture.md#notes-editor-wysiwyg-markdown)) |
| `isDone` | bool | no | `false` | Completed |
| `createdAt` | ISO 8601 date | no | now | Creation |
| `attachments` | `[Attachment]` | no | `[]` | The item's own attachments |
| `subtasks` | `[TaskItem]` | no | `[]` | Sub-items, recursive; the order is the display order |
| `reminder` | `Reminder` | no | absent | Reminder / planned date. Absent when `nil` |

### `Attachment`

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | UUID | no | Identifier |
| `fileName` | string | **yes** | Physical name in `Attachments/` (`<uuid>.<ext>`) |
| `displayName` | string | **yes** | Name shown to the user (original) |
| `createdAt` | date | no | When it was attached |

The file in `Attachments/` is not referenced by absolute path: the folder can be
moved along with the JSON.

### `Reminder`

| Field | Type | Required | Description |
|---|---|---|---|
| `date` | date | **yes** | Planned instant (UTC in the file; the app converts to the local time zone) |
| `hasTime` | bool | **yes** | `true`: alert at the exact time; `false`: "day only" reminder |
| `acknowledgedAt` | date | no | When the alert was dismissed; absent = pending |

Derived semantics (not stored): `fireDate` (exact time or start of the day),
`deadline` (exact time or end of the day), `isDue` (pending and due),
`isLate` (deadline passed, regardless of dismissal).

## Compatibility rules

- Only `title` (item), `fileName` (attachment) and `date` (reminder) are
  required. The other fields are **optional on read** and take the default from
  the table (manual `init(from:)` in `Models.swift`); old or externally generated
  files load normally.
- Unknown fields are **ignored** on read and **lost** on the next write (the
  synthesized `Codable` does not preserve them). External tools must not store
  their own metadata inside `tasks.json`.
- Duplicate `id`s are not validated; generate unique UUIDs when creating items
  externally.
- Dates must be ISO 8601 with `Z` or an offset; otherwise the whole file fails to
  decode. In that case the app copies the file to `tasks.corrupt-<date>.json`,
  logs the error and starts empty; the next change writes a new `tasks.json`, but
  the copy and `tasks.backup.json` remain.
- An attachment's `fileName` is reduced to the last path component when the file
  is resolved: nothing outside `Attachments/` can be referenced.

## Editing or generating externally

1. Quit the app (`pkill -x KTaskList`) so a debounced write does not overwrite
   your edit.
2. Edit `tasks.json` (or generate it from another source following the structure
   above).
3. Validate: `python3 -m json.tool tasks.json > /dev/null`.
4. Open the app. If something fails, check `tasks.backup.json` and the log:
   `log show --last 10m --predicate 'subsystem == "br.com.khori.ktasklist"'`.

## Preferences (`UserDefaults`)

Domain `br.com.khori.ktasklist` (`defaults read br.com.khori.ktasklist`):

| Key | Type | Default |
|---|---|---|
| `maxSubLevels` | int (1–6) | 3 |
| `showCompleted`, `showPending` | bool | true |
| `onlyLate` | bool | false |
| `viewMode` | `map` or `list` | `map` |
| `mapZoom` | double (0.5–1.6) | 1 |
| `collapsedIDs` | array of UUID | empty |
