# Contributing to KTaskList

[Português (Brasil)](CONTRIBUTING.md) · **English**

Thanks for your interest. This guide explains how to propose changes so they are
easy to review and merge.

## Before you start

- Look for an existing issue on the topic. For large changes (a new kind of view,
  a data format change, an external dependency), open an issue first to agree on
  the approach.
- Read [docs/en/architecture.md](docs/en/architecture.md): it explains the layers
  and the decisions that should not be reverted without discussion (local JSON,
  own alert window, `TaskStore` as the single source of truth).

## Environment

macOS 14+ and Swift 5.9+ (Xcode 15+ or the Command Line Tools). Run
`scripts/check-env.sh`, then:

```bash
swift build && swift test
```

To try the interface without touching your data:

```bash
KTASKLIST_DATA_DIR=/tmp/ktl KTASKLIST_OPEN_WINDOW=1 swift run KTaskList
```

## Standards

- **Language**: code and identifiers in English; comments, interface strings and
  commits in Portuguese (Brazil). Issues and pull requests may be written in
  English or Portuguese. User-facing documentation is **bilingual**: when you
  change `README.md`, `docs/*.md` or `CONTRIBUTING.md`, update the English pair
  too (`README.en.md`, `docs/en/*.md`, `CONTRIBUTING.en.md`) — and vice versa.
- **Style**: 4 spaces, `// MARK:` for sections, `///` doc comments on each type's
  public API. No external dependencies.
- **Architecture**: pure logic (tree, layout, Markdown) outside the views and
  covered by tests; views only call `TaskStore`/`AppSettings` methods.
- **Data format**: new fields on `TaskItem`, `Reminder` or `Attachment` need a
  default value so old files keep loading. When changing the format, update
  [docs/en/data-format.md](docs/en/data-format.md) and its Portuguese pair.

## Tests

- `swift test` must pass. Add tests in `Tests/KTaskListTests` for any new
  business rule (moving, filtering, layout, conversion).
- Interface changes: describe in the PR what was tested manually, in the menu bar
  panel **and** in the detached window.

## Commits and pull requests

- [Conventional Commits](https://www.conventionalcommits.org/) in Portuguese,
  imperative mood, subject up to 72 characters:
  `feat(lembretes): permitir adiar por 1 dia`, `fix(mapa): …`, `docs: …`,
  `refactor(store): …`, `test(layout): …`.
- One commit per logical block; no co-authorship trailers or tool footers.
- In the PR: what and why, how to test, screenshots when there is a visual
  change, and the matching entry in `CHANGELOG.md` ("Não lançado" section).

## Reporting bugs

Include your macOS version (`sw_vers`), whether it happened in the panel or in
the detached window, steps to reproduce and, if possible, a minimal `tasks.json`
that reproduces the problem (without personal data).
