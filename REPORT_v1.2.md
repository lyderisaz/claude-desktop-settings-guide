# Report: Settings guide v1.2 (screens drawn as HTML)

Date: 2026-12-12 · Guide v1.2 · App: Claude Desktop **19.9903.1 (f254c3)**, Windows 10, Pro plan, **New look (Beta)**.

## What changed and why

v1.1 showed one redacted PNG per section, with hotspot boxes on it. In v1.2 every screen is a **schematic drawn in
HTML** from a data file, `data/app-layout_new-look.json`, which lists each section's rows in the app's order, with the
app's own labels and descriptions. The owner chose this (option B): no screenshots are needed as proof, but the page
must say which look it shows and keep room for the other one.

| | v1.1 | v1.2 |
|---|---|---|
| Screen | Redacted PNG + 33 hotspot boxes | Drawn schematic, every row of the section |
| Rows shown | Only what fit on one screen | All 181 rows of 13 drawn screens |
| Settings without docs | Listed in the report only | Drawn in place, marked *not in docs* (131 rows) |
| Notifications, Plugins | Not in the guide | Screens of their own (they are in the app's sidebar) |
| Look | Not stated on the page | Stated on every screen and in the banner; switch *New look (Beta)* / *Old look* |
| Opened from Chat vs Code | Not shown | Switch *Settings opened from Chat / Code*; Code-only rows appear only with Code |
| Personal data | Covered with grey boxes | Never copied: tables show column names only, switches show no position |
| Section order | Docs order | The app's sidebar order |

## Coverage

Docs check (live run of `python tools/build.py`): **63 / 63** evidence quotes found, **38 / 38** doc URLs HTTP 200,
no problems reported.

| Screen | Rows drawn | Linked to a documented setting | Not in docs |
|---|---|---|---|
| Account | 16 | 4 | 12 |
| Billing | 7 | 3 | 4 |
| Usage | 8 | 5 | 3 |
| Appearance | 14 | 3 | 11 |
| Your Claude | 8 | 6 | 2 |
| Capabilities | 26 | 9 | 17 |
| Notifications | 16 | 0 | 16 |
| Privacy | 13 | 3 | 10 |
| Wellbeing | 3 | 3 | 0 |
| Plugins | 6 | 1 | 5 |
| Code | 33 | 8 | 25 |
| Desktop app | 17 | 3 | 14 |
| Outside Settings (profile menu + Connectors) | 14 | 2 | 12 |
| **Total** | **181** | **50** | **131** |

The 50 linked rows cover **49** records (Connectors is linked from both Plugins and Outside Settings). "Seen in app" is
now computed by the build from these links, and gives the same 49 ids as v1.1's `app-seen.json` (compared, no
difference). The 14 records not found are unchanged from `REPORT_v1.1.md` and now carry a *Not found in the new look*
badge on their cards. Cowork and Analytics show *Not in the new look* with the reason.

Rows counted include table rows and links; headings are not counted unless a heading itself is a setting.

## Old look: room left, not filled

- The page has a look switch. *Old look · soon* opens a placeholder that says how to add it: the profile menu's
  *Back to the old look*, then the same rows saved as `data/app-layout_old-look.json`.
- `tools/build.py` loads every `data/app-layout_*.json`, checks its record ids and screen ids, and lists each record's
  screens per look. Records and their badges then follow whichever look is selected.
- The old look was not captured. Switching to it changes a setting in the app, and the brief said not to change
  any setting.

## How the schematic handles what it cannot know

- **Switch positions** are not shown (grey neutral switch). They are the account's choices, not part of the layout.
- **Personal values** are replaced with neutral ones: "Your name", "A model", "A voice", `xxxxxxxx-xxxx-…` for the
  organization ID, `you@example.com` in the profile menu.
- **Lists** (devices, sessions, invoices, connected browsers, cloud environments) show their column names only.
  Plugins shows the kinds of entry (connector, custom connector, local MCP server, Claude in Chrome), not the
  account's own connectors.
- **Greyed-out controls** seen on the checked account are noted under the row (Release channel; Help improve our AI
  models; Delete account while subscribed).

## Checks made

- `node --check` on the page script: no syntax errors.
- In a browser at 1400 px: all 15 screens rendered in both *opened from* modes. Plugins goes from 5 to 6 rows and the
  profile menu from 13 to 14 with *Code* (the Code-only rows). Clicking a numbered row opens the details panel.
  *Old look* shows the placeholder, and the banner switches with it.
- At 375 px (mobile): the app sidebar is hidden, rows stack, and the header no longer sticks (it covered half the
  screen).
- Dark theme: readable. The ↗ marker shows on rows the docs place in another section (Preferred browser).
- Repository grep for the account's email, names, location, organization ID pattern and connector names: no hits.
  The only hit was the repo's own public GitHub Pages URL.

## Files

- Added: `data/app-layout_new-look.json`, `REPORT_v1.2.md`, `claude-desktop-settings-guide_v1.2.html`,
  `data/settings-data_v1.2.json`, `data/link-check_v1.2.json`.
- Changed: `tools/build.py` (v1.2, layouts, `LOOKS`), `tools/records.py` (screens in sidebar order, Notifications and
  Plugins added; no record changed), `tools/template.html` (schematic, look and opened-from switches, look badges;
  screenshot and hotspot tools removed), `index.html` (→ v1.2), `README.md`.
- Removed: `img/` (11 PNGs and its README), `data/hotspots.json`, `data/app-seen.json`, `tools/hotspots_v1.1.py`.
  They stay in git history (commit 28c75a6).

## Limits

- The v1.1 page is kept as history, but its screenshots were removed. Opened today, it shows "Screenshot not captured
  yet" placeholders.
- The layout was transcribed from the frames by hand. Wording was compared with the frames, but a reading slip in a
  long description is possible. The app is the reference, and the frames stay outside the repository.
- Billing, Usage, Privacy, Wellbeing and Code were captured only from a Code session. Only the Plugins section and the
  profile menu showed differences between Chat and Code. Whether these five differ when opened from Chat was not
  checked.
