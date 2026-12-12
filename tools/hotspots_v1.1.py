#!/usr/bin/env python3
"""Write data/hotspots.json and data/app-seen.json from boxes measured on the v1.1 screenshots.

Boxes are in image pixels (x0, y0, x1, y1), measured by hand on img/<screen>.png (Claude Desktop 19.9903.1,
Windows, 2026-12-12). The guide stores them in % of the image. Run with --preview to draw the boxes on copies of
the screenshots in a folder you name, to check that they line up.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BOXES = {
    # your-claude.png 1024 x 801
    "your-claude.instructions": ("your-claude", (236, 62, 998, 310)),
    "your-claude.search-chats": ("your-claude", (236, 398, 998, 442)),
    "your-claude.generate-memory": ("your-claude", (236, 467, 998, 530)),
    "your-claude.sensitive-topics": ("your-claude", (236, 556, 998, 620)),
    "your-claude.your-memory": ("your-claude", (236, 714, 998, 757)),
    "your-claude.import-memory": ("your-claude", (236, 783, 998, 800)),
    # appearance.png
    "appearance.theme": ("appearance", (236, 96, 998, 126)),
    "appearance.interface-font": ("appearance", (236, 150, 998, 180)),
    "appearance.response-font": ("appearance", (236, 203, 998, 233)),
    # capabilities.png
    "capabilities.create-edit-files": ("capabilities", (236, 262, 998, 352)),
    "capabilities.network-egress": ("capabilities", (258, 374, 998, 436)),
    "capabilities.design-systems": ("capabilities", (236, 728, 998, 792)),
    # desktop-app.png
    "desktop.release-channel": ("desktop-app", (236, 142, 998, 186)),
    "desktop.quick-entry": ("desktop-app", (236, 280, 998, 322)),
    "desktop.keep-awake": ("desktop-app", (236, 556, 998, 618)),
    # code.png
    "code.branch-prefix": ("code", (236, 468, 998, 512)),
    # privacy.png
    "privacy.help-improve": ("privacy", (236, 437, 998, 506)),
    "privacy.export-data": ("privacy", (236, 606, 998, 638)),
    "privacy.shared-chats": ("privacy", (236, 660, 998, 690)),
    # account.png
    "account.org-id": ("account", (236, 392, 998, 420)),
    "account.where-logged-in": ("account", (236, 622, 840, 800)),
    "account.logout-all": ("account", (850, 622, 998, 654)),
    # usage.png
    "usage.current-session": ("usage", (236, 142, 998, 194)),
    "usage.weekly": ("usage", (236, 220, 998, 270)),
    "usage.limit-resets": ("usage", (236, 490, 998, 640)),
    "usage.credits": ("usage", (236, 694, 998, 772)),
    # billing.png
    "billing.upgrade": ("billing", (908, 92, 998, 124)),
    "billing.payment-method": ("billing", (236, 250, 998, 300)),
    # wellbeing.png
    "wellbeing.break-reminders": ("wellbeing", (236, 100, 998, 146)),
    "wellbeing.quiet-hours": ("wellbeing", (236, 178, 998, 272)),
    "wellbeing.reflect": ("wellbeing", (236, 328, 998, 404)),
    # outside.png 1344 x 801 (profile menu at left, Settings > Plugins at right, offset x 320)
    "outside.language": ("outside", (16, 112, 276, 138)),
    "outside.connectors": ("outside", (1142, 62, 1232, 88)),
}

# Seen in the running app (top-of-section screenshot or a scrolled frame), with the path or label difference if any.
SEEN = {
    "your-claude.instructions": "",
    "your-claude.generate-memory": "label: Generate memory from chats and sessions",
    "your-claude.search-chats": "",
    "your-claude.sensitive-topics": "",
    "your-claude.your-memory": "label: Claude's memory › Open",
    "your-claude.import-memory": "label: Import memory from other AI providers › Import",
    "appearance.theme": "",
    "appearance.interface-font": "",
    "appearance.response-font": "",
    "capabilities.create-edit-files": "",
    "capabilities.network-egress": "label: Use the internet while making files",
    "capabilities.voice": "label: Voice › Style (scrolled)",
    "capabilities.spoken-language": "scrolled",
    "capabilities.computer-use": "scrolled",
    "capabilities.denied-apps": "scrolled",
    "capabilities.unhide-apps": "scrolled",
    "capabilities.design-systems": "",
    "desktop.release-channel": "greyed: Reinstall the desktop app to change the release channel",
    "desktop.quick-entry": "Windows: Quick Entry keyboard shortcut (Ctrl+Alt+Space), not a toggle",
    "desktop.keep-awake": "",
    "code.prompt-suggestions": "scrolled",
    "code.bypass-permissions": "scrolled; under Local development",
    "code.browser-tools": "scrolled; under Tools Claude can use",
    "code.worktree-location": "scrolled; dropdown (Inside project)",
    "code.branch-prefix": "",
    "code.auto-archive": "scrolled",
    "code.remote-control": "scrolled",
    "code.cli-tokens": "scrolled; row Claude Code sign-ins › Open Account, no trash can",
    "cowork.preferred-browser": "path: Settings › Capabilities › Where Claude works",
    "privacy.help-improve": "Not available for this account",
    "privacy.shared-chats": "",
    "privacy.export-data": "",
    "account.where-logged-in": "",
    "account.logout-all": "",
    "account.org-id": "shown on a Pro account",
    "account.delete": "scrolled",
    "usage.current-session": "",
    "usage.weekly": "",
    "usage.credits": "",
    "usage.limit-resets": "",
    "usage.bundles": "scrolled; label: Buy usage credits · Up to 30% off",
    "billing.payment-method": "",
    "billing.upgrade": "label: Adjust plan",
    "billing.cancel": "scrolled; Cancellation › Cancel",
    "wellbeing.break-reminders": "",
    "wellbeing.quiet-hours": "",
    "wellbeing.reflect": "label: Reflect › Your report › View",
    "outside.language": "",
    "outside.connectors": "path: Settings › Plugins › Connectors filter",
}


def size(screen):
    from PIL import Image
    return Image.open(os.path.join(ROOT, "img", screen + ".png")).size


def main():
    sizes, hot = {}, {}
    for rid, (screen, (x0, y0, x1, y1)) in BOXES.items():
        if rid not in SEEN:
            raise SystemExit(f"{rid} has a box but is not in SEEN")
        w, h = sizes.setdefault(screen, size(screen))
        hot[rid] = {"screen": screen, "x": round(100 * x0 / w, 2), "y": round(100 * y0 / h, 2),
                    "w": round(100 * (x1 - x0) / w, 2), "h": round(100 * (y1 - y0) / h, 2)}
    with open(os.path.join(ROOT, "data", "hotspots.json"), "w", encoding="utf-8") as f:
        json.dump(hot, f, indent=2)
    with open(os.path.join(ROOT, "data", "app-seen.json"), "w", encoding="utf-8") as f:
        json.dump(sorted(SEEN), f, indent=2)
    print(f"hotspots: {len(hot)}  app-seen: {len(SEEN)}")

    if "--preview" in sys.argv:
        from PIL import Image, ImageDraw
        out = sys.argv[sys.argv.index("--preview") + 1]
        os.makedirs(out, exist_ok=True)
        for screen in sizes:
            im = Image.open(os.path.join(ROOT, "img", screen + ".png")).convert("RGB")
            d = ImageDraw.Draw(im)
            for rid, (s, b) in BOXES.items():
                if s == screen:
                    d.rectangle(b, outline=(230, 0, 0), width=2)
                    d.text((b[0] + 3, b[1] + 2), rid.split(".", 1)[1], fill=(230, 0, 0))
            im.save(os.path.join(out, screen + ".png"))


if __name__ == "__main__":
    main()
