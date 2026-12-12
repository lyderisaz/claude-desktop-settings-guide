# Claude Desktop Settings — Interactive Visual Guide

An unofficial, interactive guide to every Settings screen in Claude Desktop (Chat, Code and Cowork). Each setting
links to the **live official help page**. The build checks every claim against that page.

**Open:** https://lyderisaz.github.io/claude-desktop-settings-guide/ (GitHub Pages), or
[`claude-desktop-settings-guide_v1.0.html`](claude-desktop-settings-guide_v1.0.html) directly. It is a single
self-contained file; `index.html` redirects to it.

| | |
|---|---|
| Guide version | v1.0 |
| Target app version | 19.9903.1 (not yet confirmed in *About Claude*) |
| Settings documented | 63 across 13 sections |
| Confirmed in official docs | 63 / 63 (quote found on a live page, HTTP 200) |
| Seen in the running app | 0 / 63 |
| Screenshots | 0 / 13 (placeholders) |

Full findings: [`REPORT_v1.0.md`](REPORT_v1.0.md). Original brief: [`prompt/`](prompt/).

## How it stays accurate

- **Links point to the latest docs.** Only canonical Help Center (`support.claude.com`) and Claude Code docs
  (`code.claude.com/docs`) URLs are used, never versioned copies.
- **Every record carries a verbatim evidence quote.** `tools/build.py` fetches each page, checks for HTTP 200, and
  checks that the quote is still on the page. If the docs change, the record turns *“Docs changed: re-check”*.
- **Nothing is invented.** A screen with no screenshot shows a labelled placeholder, never a mock-up. A default the
  docs don't state is shown as `unknown`.
- **Each claim has a status:** confirmed in docs, seen in app, or unverified (with the channel that failed).

## Rebuild

```bash
python3 tools/build.py
```

Behind a TLS-intercepting proxy, point Python at its CA bundle with `SSL_CERT_FILE=<bundle>`. Use `--offline` to
build without the link check.

## Finishing v1.1: screenshots and hotspots

1. Check the version in **Claude › About Claude** (macOS) or **Help › About Claude** (Windows). Set
   `TARGET_APP_VERSION` and `APP_VERSION_CONFIRMED = True` in `tools/build.py`.
2. Save one screenshot per section in `img/` (names are listed in [`img/README.md`](img/README.md)). Blur personal
   data first.
3. Open the guide, go to a section, click **Place hotspots**, select a setting in the list, then drag a box around it
   on the screenshot. Repeat for each setting.
4. Click **Export hotspots.json** and save the file as `data/hotspots.json`.
5. List the ids of the settings you saw in the app in `data/app-seen.json`, for example
   `["appearance.theme", "appearance.interface-font"]`.
6. Bump `GUIDE_VERSION` to `1.1`, run the build, update `index.html` and commit.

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
| `data/settings-data_v1.0.json` | All records with their verification results |
| `data/link-check_v1.0.json` | One row per doc URL: status and page title |
| `img/` | Screenshots (to be added) |
| `.github/workflows/update-gh-pages.yml` | Publishes `main` to `gh-pages` for GitHub Pages |

*Unofficial guide; not affiliated with or endorsed by Anthropic.*
