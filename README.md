# Claude Desktop Settings — Interactive Visual Guide

An unofficial, interactive guide to every Settings screen in Claude Desktop (Chat, Code and Cowork). Each setting
links to the **live official help page**. The build checks every claim against that page.

**Open:** https://lyderisaz.github.io/claude-desktop-settings-guide/ (GitHub Pages), or
[`claude-desktop-settings-guide_v1.1.html`](claude-desktop-settings-guide_v1.1.html) directly. It is a single
self-contained file; `index.html` redirects to it.

| | |
|---|---|
| Guide version | v1.1 |
| App version | 19.9903.1 (f254c3), confirmed in *About Claude* on Windows, new look, Pro plan |
| Settings documented | 63 across 13 sections |
| Confirmed in official docs | 63 / 63 (quote found on a live page, HTTP 200) |
| Seen in the running app | 49 / 63 |
| Screenshots | 11 / 11 sections that exist (Cowork and Analytics are not in this app) · 33 hotspots |

Full findings: [`REPORT_v1.1.md`](REPORT_v1.1.md) (v1.0: [`REPORT_v1.0.md`](REPORT_v1.0.md)). Original brief: [`prompt/`](prompt/).

## How it stays accurate

- **Links point to the latest docs.** Only canonical Help Center (`support.claude.com`) and Claude Code docs
  (`code.claude.com/docs`) URLs are used, never versioned copies.
- **Every record carries a verbatim evidence quote.** `tools/build.py` fetches each page, checks for HTTP 200, and
  checks that the quote is still on the page. If the docs change, the record turns *“Docs changed: re-check”*.
- **Nothing is invented.** A screen with no screenshot shows a labelled placeholder, never a mock-up; a section the
  app doesn't have says so. A default the docs don't state is shown as `unknown`.
- **No personal data.** Screenshots are cropped to the Settings dialog, and names, IDs, payment details, usage
  numbers, device lists and instruction text are covered with solid boxes before they enter the repository.
- **Each claim has a status:** confirmed in docs, seen in app, or unverified (with the channel that failed).

## Rebuild

```bash
python3 tools/build.py
```

Behind a TLS-intercepting proxy, point Python at its CA bundle with `SSL_CERT_FILE=<bundle>`. Use `--offline` to
build without the link check.

## Updating screenshots and hotspots

1. Check the version in **Claude › About Claude** (macOS) or **Help › About Claude** (Windows). Set
   `TARGET_APP_VERSION` and `APP_VERSION_CONFIRMED = True` in `tools/build.py`.
2. Save one screenshot per section in `img/` (names are listed in [`img/README.md`](img/README.md)). Cover personal
   data with solid boxes first, and keep unredacted captures outside the repository.
3. Measure each control's box in pixels and list it in `tools/hotspots_v1.1.py` (`BOXES`), with the ids you saw in
   the app in `SEEN`. Run `python tools/hotspots_v1.1.py --preview <folder>` to write `data/hotspots.json` and
   `data/app-seen.json` and to draw the boxes for checking. (The page's **Place hotspots** and **Export
   hotspots.json** buttons also work.)
4. Bump `GUIDE_VERSION`, run the build, point `index.html` at the new file and commit.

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
| `tools/hotspots_v1.1.py` | Hotspot boxes (pixels) and settings seen in the app; writes the two files below |
| `data/hotspots.json`, `data/app-seen.json` | Hotspots in % of each screenshot; ids seen in the running app |
| `data/settings-data_v1.1.json` | All records with their verification results |
| `data/link-check_v1.1.json` | One row per doc URL: status and page title |
| `img/` | Redacted screenshots, one per Settings section |
| `records/` | Session chat logs and change logs |
| `.github/workflows/update-gh-pages.yml` | Publishes `main` to `gh-pages` for GitHub Pages |

*Unofficial guide; not affiliated with or endorsed by Anthropic.*
