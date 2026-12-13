# Build report — Claude Desktop Settings guide v1.0

Date: 2026-12-12 · Sources checked: 38 official pages · Settings documented: 63

## 1. Version actually checked

| Item | Status | Channel |
|---|---|---|
| App version 19.9903.1 | **Unverified** | The Claude Desktop app was not available to this build: no user computer was connected, so *About Claude* could not be opened |
| Is the number plausible? | **Consistent with docs** | Claude Code docs cite Desktop versions up to v18.33141.0 (the computer-use minimum for Team/Enterprise), so 19.x fits the current numbering |
| Settings layout | **Two layouts live at once** | The Help Center describes an *updated* and an *older* Settings layout; the guide uses the updated one and lists the older path for each setting |

## 2. Coverage

| Section | Settings | Confirmed in docs | Seen in app | Screenshot |
|---|---|---|---|---|
| Your Claude | 6 | 6 | 0 | needed |
| Appearance | 3 | 3 | 0 | needed |
| Capabilities | 11 | 11 | 0 | needed |
| Desktop app | 8 | 8 | 0 | needed |
| Code | 9 | 9 | 0 | needed |
| Cowork | 2 | 2 | 0 | needed |
| Privacy | 3 | 3 | 0 | needed |
| Account | 5 | 5 | 0 | needed |
| Usage | 5 | 5 | 0 | needed |
| Billing | 4 | 4 | 0 | needed |
| Wellbeing | 3 | 3 | 0 | needed |
| Analytics | 1 | 1 | 0 | needed |
| Outside Settings | 3 | 3 | 0 | needed |
| **Total** | **63** | **63** | **0** | **0 / 13** |

How the settings were found: all 406 English Help Center articles (from the live sitemap) and the Claude Code desktop
docs were scanned for `Settings > …` paths. Mobile-only, web-only, Console and Organization-settings paths were
left out. Completeness against the real app is **unverified** until the screenshots are taken.

## 3. Links

| Result | Count |
|---|---|
| Doc URLs returning HTTP 200 | 38 / 38 |
| Evidence quotes found on the live page | 63 / 63 |
| Broken links | 0 |
| Settings with no official article | 0 |

Corrections made during the build:
- Three article slugs written from memory were wrong. The sitemap check caught them (`8325609`, `8325617`,
  `9267276`), and they were replaced with the canonical slugs.
- **Help improve our AI models:** the main article is in the Privacy Center (`privacy.claude.com`), which the build
  environment's network blocks. The record links to a Help Center article that names the setting instead. Status:
  unverified via the Privacy Center.

## 4. Differences between docs and UI (to check against screenshots)

| Finding | Evidence |
|---|---|
| **Connectors are no longer in Settings.** They are in *Customize › Connectors* | 11176164, 11175166 |
| The Code section is named **Settings › Code** in some layouts and **Settings › Claude Code** in others | Claude Code desktop docs |
| Release channel and Keep computer awake are under **Settings › Desktop app**, or **Settings › This computer › System** where the menu lists *This computer* | Claude Code desktop docs, 10065433 |
| Computer use is under **Capabilities**, or under **This computer › System** if Capabilities has no Computer use section | 14128542 |
| Voice settings are under **Capabilities › Voice**, or **General › Voice** | 11101966 |
| The Cowork *Global instructions* field was merged into **Your Claude › Instructions for Claude** | 16761823 |
| Memory has a *new* and a *legacy* experience, which show different toggles | 11817273, 12123587 |
| On Linux: no release channel, computer use or dictation; Quick Entry depends on X11 or the Wayland portal | 10065433 |
| Some Help Center paths belong to **Claude Duet for Mac** (e.g. *Settings › This Mac*, *Settings › Rules*), not Claude Desktop | 18942477, 17631495 (left out) |

## 5. Claim status legend

- **Confirmed in docs:** the doc URL returned HTTP 200 and the evidence quote is on the page.
- **Seen in app:** listed in `data/app-seen.json` after checking the running app. None yet.
- **Unverified:** the link could not be checked; the failing channel is noted.

## 6. Still open (v1.1)

1. Confirm the version in *About Claude* on macOS and on Windows.
2. Capture 13 screenshots (`img/README.md`), place hotspots in the page, and export `data/hotspots.json`.
3. Walk each section in the app: add settings the docs don't mention, mark the confirmed ones in
   `data/app-seen.json`, and flag differences with ⚠.
