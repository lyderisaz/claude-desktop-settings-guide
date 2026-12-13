# Claude Desktop Settings — Interactive Visual Guide

[![Unofficial Claude Desktop Settings visual guide: the left menu and the Account panel](img/social-preview.png)](https://lyderisaz.github.io/claude-desktop-settings-guide/)

An unofficial, interactive guide to every Settings screen in Claude Desktop (Chat, Code and Cowork). Each setting
links to the **live official help page**. The build checks every claim against that page.

**Open:** https://lyderisaz.github.io/claude-desktop-settings-guide/ (GitHub Pages), or
[`claude-desktop-settings-guide_v1.3.html`](claude-desktop-settings-guide_v1.3.html) directly. It is a single
self-contained file; `index.html` redirects to it.

| | |
|---|---|
| Guide version | v1.3 |
| App version | 19.9903.1 (f254c3), confirmed in *About Claude* on Windows, new look, Pro plan |
| Settings documented | 63 across 15 sections (12 in the app's sidebar, 2 the docs name but the new look lacks, 1 outside Settings) |
| Confirmed in official docs | 63 / 63 (quote found on a live page, HTTP 200) |
| Seen in the running app | 49 / 63 |
| Screens | Drawn as HTML from the app's own labels: **New look (Beta)** in full; **Old look** has a reserved place, not captured yet |

Full findings: [`REPORT_v1.3.md`](REPORT_v1.3.md) (earlier: [`REPORT_v1.2.md`](REPORT_v1.2.md), [`REPORT_v1.1.md`](REPORT_v1.1.md), [`REPORT_v1.0.md`](REPORT_v1.0.md)). Original brief: [`prompt/`](prompt/).

## How it stays accurate

- **Links point to the latest docs.** Only canonical Help Center (`support.claude.com`) and Claude Code docs
  (`code.claude.com/docs`) URLs are used, never versioned copies.
- **Every record carries a verbatim evidence quote.** `tools/build.py` fetches each page, checks for HTTP 200, and
  checks that the quote is still on the page. If the docs change, the record turns *“Docs changed: re-check”*.
- **Screens are schematics, labelled as such.** Each Settings section is drawn from
  `data/app-layout_new-look.json`, which lists the rows in the order the app shows them, with the app's own labels
  and descriptions. Every screen says which app version and which look it shows. Rows that match a documented
  setting are numbered and open its details; rows with no official article are marked *not in docs*. A section the
  look doesn't have says so. A default the docs don't state is shown as `unknown`.
- **No personal data.** The layout holds no names, IDs, payment details, usage numbers, device lists or instruction
  text: tables show only their column names, and switches show no position. No screenshots are published.
- **Each claim has a status:** confirmed in docs, seen in app, or unverified (with the channel that failed).

## Rebuild

```bash
python3 tools/build.py
```

Behind a TLS-intercepting proxy, point Python at its CA bundle with `SSL_CERT_FILE=<bundle>`. Use `--offline` to
build without the link check.

## Updating the screens

1. Check the version in **Claude › About Claude** (macOS) or **Help › About Claude** (Windows). Set
   `TARGET_APP_VERSION` and `APP_VERSION_CONFIRMED = True` in `tools/build.py`.
2. Open each Settings section and update `data/app-layout_new-look.json`: one entry per row, in the app's order
   (`h` for a heading; otherwise `label`, `desc`, `control`, a neutral `value`, and `rid` when the row is a setting
   in `tools/records.py`). Use `only: "code"` for rows that appear only when Settings is opened from a Code session.
   Never copy personal values.
3. **Old look:** the app's profile menu offers *Back to the old look*. Save its sections the same way as
   `data/app-layout_old-look.json`; the page's *Old look* button then draws it. Add another look to `LOOKS` in
   `tools/build.py`.
4. Bump `GUIDE_VERSION`, run the build (it reports unknown record ids and screens), point `index.html` at the new file
   and commit.

## Publishing

GitHub Pages serves the `gh-pages` branch. The workflow `.github/workflows/update-gh-pages.yml` copies `main` to
`gh-pages` on every push to `main`, and can also be run by hand from the Actions tab (**Update gh-pages › Run
workflow**). It stops if `index.html` or the file it redirects to is missing. `gh-pages` is overwritten each time, so
never edit it directly.

## Files

| Path | What it is |
|---|---|
| `tools/records.py` | Source records: label, path, older-layout paths, availability, description, doc URL, evidence quote |
| `tools/build.py` | Link and evidence checker; writes the data file and the HTML |
| `tools/template.html` | Page template (inline CSS and JS, no external dependencies) |
| `tools/social_card.py` | Makes `img/social-preview.png` from the built page (headless Edge capture, then Pillow); run after a build |
| `img/social-preview.png` | Social preview image, 1280×640, used by the pages' Open Graph tags and for the repo's social preview |
| `data/app-layout_new-look.json` | The new look's Settings sections, row by row (collected data; the page is built from it) |
| `data/settings-data_v1.3.json` | All records with their verification results and where each appears in each look |
| `data/link-check_v1.3.json` | One row per doc URL: status and page title |
| `claude-desktop-settings-guide_v1.0.html` … `_v1.2.html` | Earlier builds, kept as history (v1.1's screenshots were removed in v1.2) |
| `records/` | Session chat logs and change logs |
| `.github/workflows/update-gh-pages.yml` | Publishes `main` to `gh-pages` for GitHub Pages |

*Unofficial guide; not affiliated with or endorsed by Anthropic.*
