# KTaskList privacy policy

[Português (Brasil)](../privacidade.md) · **English**

Last updated: 2026-12-14 · Applies to KTaskList 1.0.0 and later.

## Summary

**KTaskList does not collect, transmit or share any data.** Everything you create
stays on your Mac only. Because the app is open source, anyone can verify this
statement at <https://github.com/khoriati/KTaskList>.

```mermaid
flowchart LR
    voce(["You"]) --> app["KTaskList"]
    app --> disco[("Data folder<br/>on your Mac")]
    app x--x fora["Servers · analytics · advertisers · third parties"]
    style fora stroke:#d33,stroke-dasharray: 5 4,color:#d33
```

| Question | Answer |
|---|---|
| Does the app collect personal data? | No |
| Does the app access the internet? | No — the code contains no network calls |
| Is there an account, sign-up or login? | No |
| Is there telemetry, analytics or crash reporting? | No |
| Are there ads or trackers? | No |
| Are there third-party SDKs or libraries? | No — only Apple frameworks (SwiftUI, AppKit, Foundation) |
| Does the app ask for system permissions? | No (no notifications, contacts, calendar, camera, microphone or location). In the store version, the app only reads the files and folders you pick or drag in |
| Is data sold or shared? | The author holds no data to sell or share |

## What data exists and where it lives

The data is created by you and written exclusively to your computer, in
`~/Library/Application Support/KTaskList/` (GitHub Releases version) or in
`~/Library/Containers/br.com.khori.ktasklist/` (Mac App Store version, which runs
in the App Sandbox):

| Data | Where |
|---|---|
| Items, notes, reminders and attachment metadata | `tasks.json` and `tasks.backup.json` |
| Copies of the files you attach | `Attachments/` |
| Preferences (view, zoom, filters, level limit) | `UserDefaults`, domain `br.com.khori.ktasklist` |

The author has no access to any of these files. If you use system backup (Time
Machine, iCloud Drive for your user folder, or third-party tools), those services
may copy the data folder according to **their** policies; that is configured by
you, outside KTaskList.

## Links and attachments

- `http`, `https` and `mailto` links you write in notes open, when clicked, in
  your default browser or mail app. Browsing from there is governed by the policy
  of the destination site or service.
- Attachments are opened by the default macOS app for that file type.

## How to delete your data

Remove the app and the data folder:

```bash
rm -rf "/Applications/KTaskList.app"
rm -rf "$HOME/Library/Application Support/KTaskList"       # Releases version
rm -rf "$HOME/Library/Containers/br.com.khori.ktasklist"    # Mac App Store version
defaults delete br.com.khori.ktasklist
```

## Children

KTaskList collects no data from anyone, including children.

## Changes to this policy

Changes are recorded in this file's history in the
[repository](https://github.com/khoriati/KTaskList/commits/main/docs/en/privacy.md)
and in the [CHANGELOG](../../CHANGELOG.md). If a future version ever uses the
network (for example, optional sync), this policy will be updated **before** the
release.

## Contact

- Questions and requests: [GitHub Issues](https://github.com/khoriati/KTaskList/issues)
- Author: Marcos Khoriati — [linkedin.com/in/khoriati](https://www.linkedin.com/in/khoriati)
