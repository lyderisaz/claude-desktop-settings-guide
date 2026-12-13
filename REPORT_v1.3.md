# Report: Settings guide v1.3 (screens drawn in full)

Date: 2026-12-13 · Guide v1.3 · App: Claude Desktop **19.9903.1 (f254c3)**, Windows 10, Pro plan, **New look (Beta)**.

## Why this version

The owner looked at the published v1.2 and saw that the lower parts of the screens were not drawn in full. The frames
do reach the bottom of every section (the last frame of each one was checked again), and v1.2 did draw the bottom rows.
But v1.2 cut corners:

| Gap in v1.2 | Where | v1.3 |
|---|---|---|
| Tables showed only their column names | Where you're logged in, Trusted devices, Local devices, Invoices, Cloud environments, Connected browsers, Sites used by plugins | Drawn with example rows (neutral values, captioned "Example rows… not real data") |
| Code theme pickers squeezed into one dropdown | Appearance › Code | Two pickers (Claude Light, Claude Dark), each with the app's three-line diff preview |
| Usage bars without their text | Usage | Each bar shows "N%" and its "Now: …" line; Projects credit with "N% used" |
| Missing lines and links | Usage (spend-limit line, "Last updated"), Code (Show folders, safe-usage link), Capabilities (info note, "No apps denied…", extra lines), Account, Privacy | Added from the frames |
| Shortened descriptions | Code, Account, Appearance, Capabilities, Your Claude, Notifications, Desktop app | Full text from the frames |
| Greyed controls drawn as normal | Artifacts, Help improve our AI models, Release channel, Delete account | Drawn dimmed |
| "not in docs" on information lines and links | Usage, Privacy and others | Only on real controls |

Personal values stay out: example table rows use "City, Region, CC", "Date", "$0.00", "YOUR-PC", "••••••". Plugins shows
each kind of entry once, not the account's connectors. Switch positions are still not shown.

## Documented settings now live inside the panels

Owner's feedback on the first v1.3 draft: "'1 Where you're logged in / Settings › Account' must be in the Account
panel, not below it". Since v1.1 each section had a separate list of numbered cards under the picture. The redraw
kept that list, so the panel rows had no docs information and their numbers were out of order (Account: 3, 2, 1, 5).
Section 4 was missing from the panel altogether.

- The card list under the panel is gone. Each numbered row in the panel now carries the official description,
  plan, OS and admin badges, the docs status and an **Official docs ↗** link. When the docs name the setting
  differently, the row says so, for example "In the docs: Where you're logged in".
- Rows are numbered in the order they appear in the panel (Account 1–5, Code 1–9, and so on).
- Documented settings the look lacks are listed at the bottom of the same panel, under "In the docs, not found in
  this look". For Account that is Organization help contact. Cowork and Analytics list theirs under the "not in this
  look" note.
- Check run on all 15 sections: every record of a section is inside its panel, the numbers run in order, every
  linked row has its docs link, and there are no cards below any panel.

## Section numbers in the left menu

Owner: the left menu showed "Account [5]" and "Notifications [0]", which read like section numbers and made no sense.
The figure was the number of documented settings in the section, after filters.

- The sections are now numbered **1–12** in the same order and groups as the app's own sidebar. **13** is Outside
  Settings, under "Outside the Settings window". Cowork and Analytics have no number, under "In the docs, not in the
  new look". The page heading carries the same number.
- The count is gone from the menu, at the owner's request. A first try spelled it out as "5 documented", which was
  just as unclear. Under each name the menu keeps only "Older: …", where the docs put these settings in earlier
  versions. Notifications has no such line, because the docs don't describe it.
- Row numbers inside the panels did not change. Checked on all 15 sections: Account 1–5, Billing 1–4, Usage 1–5,
  Appearance 1–3, Your Claude 1–6, Capabilities 1–11, Privacy 1–3, Wellbeing 1–3, Code 1–9, Desktop app 1–8,
  Cowork 1–2, Analytics 1, Outside 1–3.
- The docs block of each row now spans the full row width. Before, a long value such as the Organization ID
  squeezed it into a narrow column.

## Guide notes look different from app text

Owner: explanatory texts such as "Schematic, not a screenshot: drawn from…" must look different from the app's own
text.

- Every text the guide adds is now **italic and violet, with a side bar**. Light theme uses #6a4c9c and dark theme
  #c4a7ff. The style covers the legend under each panel, notes under rows (e.g. "Shown on a Pro account too."), the
  "Example rows…" caption under tables, the "In the docs, not found in this look" group, the "Opened from Code only"
  and "not in docs" tags, and the profile-menu caption.
- Seven guide texts had been stored as app text in the layout. They now sit in a separate `gnote` field: Billing
  "Your plan", the Usage summary, the Your Claude instructions box, Plugins "In this project" and "Active", and the
  Outside Settings Connectors row. The three made-up Usage reset lines now use app-style placeholders: "Resets at
  HH:MM", "Resets MMM D, HH:MM", "Expires MMM D at HH:MM".
- The app's own text keeps the normal style. The docs block, with the official description and link, keeps its
  blue side bar.
- Row notes moved to the full row width, so long controls such as the Plugins filter no longer squeeze them.

## Filter bar: what is drawn vs what the docs say

Owner: only the Pro plan on Windows was captured, so the other plans and systems should not look selectable. A
filter by the docs must say that it is one.

- **OS · Plan · look** say what the drawing comes from. **Windows**, **Pro** and **New look (Beta)** are selected.
  The other systems and plans stay in the lists, greyed out with "— not captured", and the tooltips say what was
  captured. The page reads the captured values from the layout files, so a future layout captured on Free or
  macOS turns that option on without a template change.
- **"Docs list it for"** is a separate dashed group with **Any mode / Chat / Code / Cowork**, **Any OS** and **Any
  plan**. It greys out the settings that the official docs do not list for the choice. The drawing does not
  change. For example, "Any plan → Pro" greys out Organization ID, which the docs list for Team and Enterprise,
  while the row's note says the app shows it on Pro too.
- How it got here: a first try kept a bare **Any** in Plan, which filtered by the docs' plans without saying so.
  The owner found it unclear, so it was removed. The owner then pointed out that a clear name would have fixed
  it without removing anything. The docs filter came back under that name, and the same principle was applied
  to OS and mode.

## Social preview image

Owner: an image for sharing the guide on social media was missing.

- `img/social-preview.png` is 1280×640 and 141 KiB. It shows an "Unofficial" pill, the title and a one-line
  description on the left, and a capture of the built page on the right (the left menu and the Account panel). The
  capture is the schematic with placeholder values, so it holds no personal data.
- `tools/social_card.py` makes it in two steps. Headless Microsoft Edge captures the built page at 2× scale, and
  Pillow lays out the card. The capture stays in a temporary folder and is never saved to the repo. msedge.exe
  returns before its headless child has written the file, so the script waits for the file to stop growing.
- The guide page and `index.html` now carry `description`, Open Graph tags (`og:title`, `og:description`, `og:url`,
  `og:image` with size and alt text) and `twitter:card = summary_large_image`. A shared link to the site shows the
  card.
- GitHub's own repository social preview cannot be set through the API. The owner uploads the same file under
  Settings → General → Social preview.

## Coverage

- Docs check (live run): **63 / 63** evidence quotes found, **38 / 38** doc URLs HTTP 200.
- Seen in the new look: **49 / 63**, the same ids as in v1.1 and v1.2.
- Drawn rows, counting the Code-mode view: **173** rows plus **22** example table rows. **49** rows link to
  documented settings, and **102** controls are marked *not in docs*. (v1.2 counted 131 *not in docs* because it
  also tagged information lines and links.)

## Checks made

- `node --check` on the page script: no errors.
- In a browser: all 15 screens in both *opened from* modes; no script errors. Checked the bottoms of Code, Billing,
  Usage and Appearance, and the dark preview, against the frames.
- Grep of the layout and page for the account's names, email, location, organization ID, device name, device ID,
  role and connector names: no hits.

## Files

- Changed: `data/app-layout_new-look.json` (rows completed), `tools/template.html` (table rows, theme previews,
  links, second lines, info notes, dimmed controls, meter text), `tools/build.py` (v1.3), `index.html` (→ v1.3),
  `README.md`.
- Added: `claude-desktop-settings-guide_v1.3.html`, `data/settings-data_v1.3.json`, `data/link-check_v1.3.json`,
  `REPORT_v1.3.md`.
- v1.2 files are left as published.

## Limits

- The old look is still not captured: switching to it changes an app setting.
- Billing, Usage, Privacy, Wellbeing and Code were captured only from a Code session.
- The text was copied by hand from the frames, and a slip in a long description is possible.
