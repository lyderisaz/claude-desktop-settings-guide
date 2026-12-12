# Build report — Claude Desktop Settings guide v1.1

Date: 2026-12-12 · App checked: Claude Desktop **19.9903.1** on Windows 10, Pro plan · Settings documented: 63 ·
Seen in the app: 49 · Screenshots: 11 (2 sections do not exist in this app) · Hotspots: 33

## 1. Version actually checked

| Item | Value | Channel |
|---|---|---|
| App version | **19.9903.1 (f254c3)**, build dated Dec 10, 2026, 10:37 PM | *Help › About Claude* window, read from a screen capture |
| Same number from the installed app | 19.9903.1 | File and product version of the running `AnthropicClaude\app-19.9903.1\claude.exe`, and *Settings › Desktop app › Desktop app version* |
| Platform | Windows 10 Pro (`Claude for Windows`) | About window |
| Plan | Pro (individual) | Settings › Billing (value redacted in the screenshot) |
| Layout | **New look (Beta)**: the profile menu offers *Back to the old look*. Settings opens as a dialog over the window | Profile menu |

What this means for the guide: the screenshots show the **new look on Windows, Pro plan**. The old look, macOS,
Linux and Team or Enterprise accounts can show different sections (see §6).

### How the screenshots were taken

The computer-use tool could not drive the Claude app. The app hosts this session, and the tool leaves its window
out of both its screenshots and its front-window check, so clicks were refused ("The desktop shell is frontmost").
That guard was not worked around. Instead, the user opened each screen, and a script captured the window every
2 seconds straight from the screen (Windows `CopyFromScreen`), keeping a frame only when the picture changed: 143 raw
frames. One frame per section was picked, cropped to the Settings dialog and redacted (§7). Raw frames stayed in the
session's scratch folder, outside the repository, and were never committed. No setting was changed during the capture.

## 2. Coverage

| Section | Documented | Seen in app | Hotspot on screenshot | Screenshot |
|---|---|---|---|---|
| Your Claude | 6 | 6 | 6 | `your-claude.png` (top; Import button and Export memory below) |
| Appearance | 3 | 3 | 3 | `appearance.png` (top) |
| Capabilities | 11 | 8 | 3 | `capabilities.png` (top; Voice, Computer use and more below) |
| Desktop app | 8 | 3 | 3 | `desktop-app.png` (top) |
| Code | 9 | 8 | 1 | `code.png` (top; most Code settings are below) |
| Cowork | 2 | 1 | 0 | **No such section** in this app |
| Privacy | 3 | 3 | 3 | `privacy.png` (top) |
| Account | 5 | 4 | 3 | `account.png` (top) |
| Usage | 5 | 5 | 4 | `usage.png` (top) |
| Billing | 4 | 3 | 2 | `billing.png` (top) |
| Wellbeing | 3 | 3 | 3 | `wellbeing.png` (whole section) |
| Analytics | 1 | 0 | 0 | **No such section** on this Pro account |
| Outside Settings | 3 | 2 | 2 | `outside.png` (profile menu + Settings › Plugins) |
| **Total** | **63** | **49** | **33** | **11 / 11 existing** |

"Seen in app" counts a control seen in any captured frame, including frames scrolled below the top of a section.
A hotspot can only sit on the saved top-of-section screenshot, so 16 seen settings have no hotspot.
All 63 evidence quotes were found again on live pages (38 / 38 doc URLs returned HTTP 200).

### Documented but not seen (14)

| Record | Why not seen |
|---|---|
| `capabilities.computer-use-mode` | macOS only; this is Windows |
| `capabilities.meetings-autojoin`, `capabilities.meetings-external` | Team and Enterprise only; this is a Pro account |
| `desktop.extensions`, `desktop.extensions-advanced` | No *Extensions* entry under Desktop app. Local MCP servers are listed in **Settings › Plugins** instead |
| `desktop.local-mcp` | Plugins lists entries marked *Local MCP server*, but no status or logs view was seen |
| `desktop.voice-shortcut` | Documented for macOS (Caps Lock toggle). Windows shows a different control: **Dictation shortcut** (Ctrl+D dropdown) |
| `desktop.dispatch` | Temporary card for affected users; not shown |
| `code.org-starting-values` | Team and Enterprise only |
| `cowork.global-instructions` | No Cowork section |
| `account.help-contact` | Team and Enterprise only |
| `billing.invoice-name` | The docs place it in the add or update payment-method form, which was not opened (no buttons were pressed) |
| `analytics.page` | Team and Enterprise only |
| `outside.import-export` | Only on Claude Desktop deployed on a cloud provider |

## 3. Settings seen in the app but missing from the records

None was added to `tools/records.py`. A new record needs an official Help Center or code.claude.com quote, and none
of these has a quote that places it in Settings. The v1.0 build scanned all 406 Help Center articles for
`Settings > …` paths, and these names were not among them. The Claude Code desktop docs (`desktop.md`, fetched
2026-12-12) name only *Keep cookies* and *Open links in built-in browser*, and place both in the Browser pane's ⋯
menu, not in Settings.

| Where in the app | Settings with no record |
|---|---|
| Your Claude | Manage apps that use Claude's memory · Export memory |
| Appearance | Transcript width · Zoom · Motion · Contrast · Popups · Dynamic conversations (virtualization) · Scroll to the bottom on send · Single-key shortcuts · Code (light and dark code theme) · Code font · Code font size |
| Capabilities | Artifacts · Charts and diagrams in chat · Allowed websites · Allow plugin-listed web requests (Sites used by plugins) · Voice › Speed · Claude in Chrome · Site permissions › Default for all sites · Connectors in new chats · Suggest connectors · Switch models when a message is flagged · Switch models in Claude Code on this computer · Claude Science › Manage · Let Claude Science run code on this computer · Remote compute › Your cluster or server · Projects › Default model for coordinator · Default model for threads · Reset active threads to default |
| **Notifications** (whole section, not in the guide) | Push: Finished responses · Questions and permission requests · Scheduled tasks · Code session updates · Code permission requests · Projects · Dispatch messages. Email: Scheduled task emails · Mentions and replies · Comments on your artifacts · Artifacts shared with you. On this computer: Permission requests · Questions · Task complete · Notification sound · Draw attention on notifications |
| Privacy | How we protect your data · How we use your data · Location metadata · Your privacy choices · Shared artifacts · Uploaded files · Your feedback · Memory preferences · Shared Code sessions · Delete sessions stored by Anthropic |
| Account | Profile photo · Full name · What should Claude call you? · Personalized greetings · What best describes your work? · Two-step verification › Text message codes · Trusted devices · Passkey · Require trusted devices · Local devices · Chrome on your computer › Let Claude connect to Chrome without asking |
| Usage | Usage we're covering for you (promotional credits) · Monthly spend limit |
| Billing | Add payment method · Usage credits › Buy usage credits · Auto-reload · Tax ID · Invoices |
| **Plugins** (whole section, not in the guide) | Filter: All / Connectors / Skills · *In this project* (only when Settings is opened from a Code session) · Active connectors, local MCP servers and skills |
| Code | Personal instructions · Auto memory · Output style · settings.json · Label sessions by status · Default transcript view · Code theme and font · Import from another editor · Dynamic workflows · Summary and next steps · When you ask for an unrelated task · Open pull requests automatically · Open as draft · Auto-fix pull requests · Auto-open files Claude writes · Keep cookies · Allowed sites · Archive inactive sessions · Let your phone and claude.ai start sessions here · Sessions with no folder · Folders · Keep computer awake while Claude works · Keep awake on battery power · Keep this computer awake for Remote Control · Cloud environments |
| Desktop app | Desktop app version · Run on startup · Dictation shortcut · Keyboard shortcuts · System tray · Pause downloads on metered connections · Ask where to save downloads · Storage · Storage folder · Trusted folders · Browser use › Connected browsers · Open links in built-in browser · Allowed sites |
| Profile menu | Usage (with percentage) · Help · Send feedback (Code only) · New look › Back to the old look · Upgrade plan · Get apps and extensions · Share guest passes · Get API keys |
| Settings dialog | *API keys* link at the bottom of the sidebar |

## 4. Docs paths and labels that differ from the app

| Record | Docs say | App 19.9903.1 shows |
|---|---|---|
| Settings sidebar | 13 sections, including Cowork and Analytics | 12 entries: Account, Billing, Usage · Appearance, Your Claude, Capabilities, Notifications, Privacy, Wellbeing · Plugins, Code · Desktop app. **No Cowork, no Analytics**; **Notifications** and **Plugins** are extra |
| `cowork.preferred-browser` | Settings › Cowork | Settings › **Capabilities › Where Claude works** › Preferred browser |
| `outside.connectors` | Customize › Connectors | Settings › **Plugins**, *Connectors* filter |
| `code.cli-tokens` | Settings › Claude Code, trash can icon | Settings › Code › **Claude Code sign-ins › Open Account** (sign-ins are listed under Account › Where you're logged in) |
| `code.worktree-location` | text field | dropdown (*Inside project*) |
| `code.bypass-permissions`, `code.browser-tools` | Settings › Code | Same, under the subheads *Local development* and *Tools Claude can use* |
| `your-claude.generate-memory` | Generate memory from chats | **Generate memory from chats and sessions** |
| `your-claude.your-memory` | Your memory › Manage | **Claude's memory › Open** |
| `your-claude.import-memory` | Start import | **Import memory from other AI providers › Import** |
| `your-claude.instructions` | Instructions for Claude | **Instructions** (as the record already notes for the newest layout) |
| `capabilities.network-egress` | Allow network egress | **Use the internet while making files** |
| `capabilities.voice` | Voice (choose a voice) | Voice › **Style** |
| `desktop.quick-entry` | macOS: double-tap Option, toggle | Windows: **Quick Entry keyboard shortcut** field (Ctrl+Alt+Space) |
| `desktop.release-channel` | dropdown | greyed out: *Reinstall the desktop app to change the release channel* |
| `account.org-id` | Team and Enterprise | Also shown on this **Pro** account |
| `usage.bundles` | Buy usage bundles | **Buy usage credits · Up to 30% off** (also in Billing) |
| `billing.upgrade` | Upgrade plan | **Adjust plan** |
| `billing.cancel` | Cancel | Cancellation › **Cancel** |
| `wellbeing.break-reminders`, `wellbeing.quiet-hours` | Settings › Wellbeing | Same section, under the heading *Time and focus* |
| `wellbeing.reflect` | Reflect › View | Reflect › **Your report** › View |
| `privacy.help-improve` | toggle | toggle greyed out: *Not available for this account* |

## 5. Settings opened from Chat vs from Code

The user noticed that Settings may differ depending on where it is opened. The same sections were captured both ways
and compared pixel by pixel:

| What | From Chat | From Code |
|---|---|---|
| Sidebar (12 entries) | identical | identical |
| Account, Appearance, Your Claude, Capabilities, Notifications, Desktop app (top of each) | identical | identical (only the dimmed window behind the dialog differs) |
| Plugins | starts with *Active* | adds an **In this project** block with the session's repository above *Active* |
| Profile menu | no *Send feedback* | adds a greyed **Send feedback** item |

Billing, Usage, Privacy, Wellbeing and Code were opened only from Code, so they were not compared.

## 6. What the screenshots cannot show

- **Old look:** the profile menu offers *Back to the old look*. That layout was not opened (it is a setting change).
- **macOS and Linux:** not checked. macOS-only controls (computer-use mode, Caps Lock dictation, double-tap Option)
  are absent on Windows.
- **Team and Enterprise:** not checked. Their extra controls (Meetings, Analytics, organization help contact, starting
  values from your organization) are absent on Pro.
- **Below the fold:** each screenshot shows the top of its section. The guide says per screen what is below; those
  settings were seen in scrolled frames but have no hotspot.

## 7. Redaction per screenshot

Solid grey boxes, drawn before any file entered the repository. Every image was opened and checked afterwards.

| Screenshot | Redacted (category, not values) |
|---|---|
| `your-claude.png` | Instructions text |
| `appearance.png` | Nothing personal visible |
| `capabilities.png` | Nothing personal visible |
| `desktop-app.png` | Nothing personal visible |
| `code.png` | Custom output-style name |
| `privacy.png` | Nothing personal visible |
| `account.png` | Avatar initial · full name · preferred name · work description · organization ID · device and session list (devices, locations, dates) |
| `usage.png` | Plan name · usage percentages and bars · reset and expiry times · credit balance |
| `billing.png` | Plan, billing period and renewal date · payment card (brand, last digits, expiry) · credit balance |
| `wellbeing.png` | Nothing personal visible |
| `outside.png` | Email address · display name and plan · usage percentage · list of connected apps |

Each screenshot is cropped to the Settings dialog, so the sidebar of chats and sessions behind it is not in the
image. The dialog's 1-pixel top edge, where the window behind showed through, was repainted.

## 8. Files changed in v1.1

| File | Change |
|---|---|
| `img/*.png` | 11 redacted screenshots |
| `data/app-seen.json` | 49 record ids seen in the app |
| `data/hotspots.json` | 33 hotspot boxes, in % of each image |
| `tools/hotspots_v1.1.py` | Measured pixel boxes and seen notes; writes the two data files; `--preview` draws the boxes for checking |
| `tools/build.py` | `GUIDE_VERSION = "1.1"`, `TARGET_APP_VERSION = "19.9903.1"`, `APP_VERSION_CONFIRMED = True` |
| `tools/records.py` | Screen notes only (`shot_note`, and `absent` for Cowork and Analytics); no record added or changed |
| `tools/template.html` | Shows the screen note under each screenshot, a *Not in this app version* panel for absent sections, and the count of absent sections in the banner |
| `index.html` | Points at `claude-desktop-settings-guide_v1.1.html` |
| `claude-desktop-settings-guide_v1.1.html`, `data/settings-data_v1.1.json`, `data/link-check_v1.1.json` | Build output |
| `records/2026-12-12_v1.1_*.md` | Session chat log and change log |

Hotspots were checked twice: drawn on copies of the screenshots, and read back from the built page at 1400 px width
(each box's position matched its measured value). Below 860 px the page hides hotspots by design.
