"""Make the social preview image (img/social-preview.png, 1280x640).

Step 1 captures the built guide page with headless Microsoft Edge (Windows).
Step 2 lays the capture out on a card with the title, using Pillow.

    python tools/social_card.py            # uses claude-desktop-settings-guide_v<GUIDE_VERSION>.html

The page is a schematic with neutral placeholder values, so the capture holds no personal data.
"""
import pathlib
import subprocess
import sys
import tempfile
import time

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from build import GUIDE_VERSION  # noqa: E402

EDGE = pathlib.Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
FONTS = pathlib.Path(r"C:\Windows\Fonts")
OUT = ROOT / "img" / "social-preview.png"
W, H = 1280, 640


def capture(page: pathlib.Path, shot: pathlib.Path) -> None:
    url = page.as_uri() + "#account"
    # A separate profile and --no-sandbox: without them Edge hands off to a running instance and writes nothing.
    subprocess.run([str(EDGE), "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                    f"--user-data-dir={shot.parent / 'edge-profile'}",
                    "--force-device-scale-factor=2", "--window-size=1100,900",
                    "--virtual-time-budget=4000", f"--screenshot={shot}", url],
                   check=True, capture_output=True, timeout=120)
    # msedge.exe returns before its headless child has written the file: wait until it exists and stops growing.
    size = -1
    for _ in range(60):
        time.sleep(0.5)
        if shot.exists() and shot.stat().st_size == size > 0:
            return
        size = shot.stat().st_size if shot.exists() else -1
    raise SystemExit(f"Edge wrote no screenshot to {shot}")


def card(shot: pathlib.Path) -> Image.Image:
    bg, ink, muted, accent = (247, 247, 245), (29, 29, 27), (93, 93, 88), (37, 87, 167)
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    bold = ImageFont.truetype(str(FONTS / "segoeuib.ttf"), 52)
    reg = ImageFont.truetype(str(FONTS / "segoeui.ttf"), 26)
    small = ImageFont.truetype(str(FONTS / "segoeui.ttf"), 21)

    # Left: title block
    x = 64
    d.rounded_rectangle((x, 70, x + 150, 106), 18, fill=(230, 238, 251))
    d.text((x + 18, 74), "Unofficial", font=small, fill=accent)
    y = 132
    for line in ("Claude Desktop", "Settings —", "Visual Guide"):
        d.text((x, y), line, font=bold, fill=ink)
        y += 64
    y += 18
    for line in ("Every Settings screen, drawn", "from the app, with links to", "the official help pages."):
        d.text((x, y), line, font=reg, fill=muted)
        y += 36
    d.text((x, H - 70), f"v{GUIDE_VERSION} · lyderisaz.github.io/claude-desktop-settings-guide", font=small, fill=muted)

    # Right: the page capture, cropped to the menu and panel, with a frame and shadow
    src = Image.open(shot).convert("RGB")
    k = src.width / 1100                      # capture scale (2 with the device scale factor)
    crop = src.crop((0, int(150 * k), src.width, int(900 * k)))   # below the filter bar: menu and Account panel
    pw = 640
    ph = int(crop.height * pw / crop.width)
    crop = crop.resize((pw, ph), Image.LANCZOS)
    px, py = W - pw - 44, (H - ph) // 2
    shadow = Image.new("RGBA", (pw + 24, ph + 24), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((12, 14, pw + 12, ph + 14), 14, fill=(0, 0, 0, 40))
    img.paste(shadow, (px - 12, py - 12), shadow)
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw - 1, ph - 1), 12, fill=255)
    img.paste(crop, (px, py), mask)
    d.rounded_rectangle((px, py, px + pw - 1, py + ph - 1), 12, outline=(226, 225, 220), width=2)
    return img


def main() -> None:
    page = ROOT / f"claude-desktop-settings-guide_v{GUIDE_VERSION}.html"
    with tempfile.TemporaryDirectory() as tmp:
        shot = pathlib.Path(tmp) / "page.png"
        capture(page, shot)
        OUT.parent.mkdir(exist_ok=True)
        card(shot).save(OUT, optimize=True)
    print(f"{OUT.relative_to(ROOT)}  {OUT.stat().st_size // 1024} KiB")


if __name__ == "__main__":
    main()
