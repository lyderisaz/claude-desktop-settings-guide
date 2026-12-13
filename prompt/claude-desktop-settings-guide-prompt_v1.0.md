# Prompt: Claude Desktop Settings — Interactive Visual Guide (v1.0)

## Role
You are a technical writer and front-end developer. You build accurate, verifiable product documentation as a single self-contained webpage.

## Goal
Build an **interactive visual guide to every Settings screen in the Claude Desktop app** (both the **Chat** and **Code** modes), for app version **19.9903.1**. On each screenshot, clickable hotspots explain each setting and link to the **current official help documentation**.

## Inputs
| Input | Value |
|---|---|
| App | Claude Desktop (macOS and Windows) |
| Target version | `19.9903.1`. Check it in the app's **About** dialog first. If the installed version is different, record the real one and use it everywhere. |
| Screenshots | Real captures of the installed app at that version. If you cannot capture a screen, insert a clearly labelled placeholder (`[SCREENSHOT NEEDED: <path>]`). Never draw a mock-up and present it as the real UI. |
| Doc sources (priority order) | 1. `support.claude.com` (Help Center) 2. `code.claude.com/docs` (Claude Code) 3. `docs.claude.com` / `docs.anthropic.com` 4. Official release notes |

## Scope
1. **List the Settings tree from the app itself.** Do not rely on memory or older docs. Cover every section and sub-page you find: account and profile, appearance, privacy, billing and plan, capabilities and features, connectors and extensions, Claude Code / developer settings, and any others the app shows.
2. Record any setting that is limited by **plan** (Free / Pro / Max / Team / Enterprise), **OS**, or **admin policy**.
3. Out of scope: claude.ai web-only settings, the mobile apps, and the CLI `settings.json`. Mention them only where a desktop setting points to them.

## Data model (one record per setting)
```yaml
id: settings.privacy.memory        # stable slug
label: "Memory"                    # exact UI text
path: Settings › Privacy › Memory  # breadcrumb
mode: chat | code | both
control: toggle | dropdown | button | text | link
default: "On"                      # as observed; "unknown" if unverified
availability: { plans: [Pro, Max, Team], os: [macOS, Windows], admin_lockable: true }
description: "1–2 sentences: what it does and the effect of changing it."
doc_url: "https://support.claude.com/..."   # evergreen URL, no version-specific anchors
doc_title: "Exact title of the help article"
verified: { app_version: "19.9903.1", date: "YYYY-MM-DD", link_status: 200 }
hotspot: { screen: "privacy.png", x: 42.5, y: 31.0, w: 20.0, h: 4.5 }  # % of image size
```

## Resolving the version contradiction
The **screenshots are pinned** to one version, but the **links must always point to the latest docs**. Handle it like this:
- Link only to **canonical, evergreen** help URLs (article pages, not dated or version-numbered copies).
- Show a header banner: *"Screenshots: v19.9903.1 · Docs links: live · Last verified: YYYY-MM-DD"*.
- If a doc describes UI that no longer matches the screenshot, flag the hotspot with ⚠ and add a one-line "Docs differ" note.
- If no official article exists for a setting, write `doc_url: null` and label it **"No official doc found"**. Never invent a URL.

## Webpage requirements
- **One self-contained HTML file.** Inline CSS and JS, with images embedded as base64 or placed in an `img/` folder next to it. No external CDNs.
- **Layout:** left sidebar showing the Settings tree; main pane with the screenshot and its hotspot overlay.
- **Hotspots:** positioned in % so they scale with the image. On hover or focus, show a tooltip with the label, a short description and badges (plan / OS / mode). On click, open a side panel with the full record and a **"Read official docs ↗"** link (opens in a new tab).
- **Toggles:** Chat / Code / All · macOS / Windows · Show hotspot outlines.
- **Search** across labels, descriptions and paths. A result jumps to the screen and highlights the hotspot.
- **Deep links:** `#settings.privacy.memory` opens that hotspot directly.
- **Accessibility:** hotspots are keyboard-reachable (`Tab`, `Enter`, `Esc`), have ARIA labels and visible focus, and meet WCAG AA contrast. Support light and dark themes.
- **Responsive:** on narrow screens, hotspots turn into a numbered list under the image.
- **Footer:** app version, date of the last link check, list of sources, and the guide version.

## Verification (do this before delivering)
1. Every setting visible in the app has a record. Report the count per section.
2. Every `doc_url` returns HTTP 200 and its page title matches `doc_title`. List any failures.
3. No hotspot overlaps another or falls outside its image.
4. No fabricated content. Mark each claim as **confirmed** (seen in the app or docs), **absent**, or **unverified (channel: …)**.

## Deliverables
1. `claude-desktop-settings-guide_v1.0.html` (plus `img/` if images are not embedded)
2. `settings-data_v1.0.json`: all records
3. Short report: version actually checked, coverage table, broken or missing doc links, and differences between docs and UI.

---
*Prompt version v1.0*
