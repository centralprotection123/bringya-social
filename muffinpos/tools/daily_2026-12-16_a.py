"""Dec 16 10:00 Edmonton: Retail & mobile shops – last-minute gift rush, fast barcode checkout.
Zoom card of the REAL desktop POS search bar (F2 + barcode-scan icon, highlight ring) + zoom of its real
shortcut bar (F2 Search / Enter Add), plus a 'before / with MuffinPOS' pair and a hardware chip row."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1216/")
from batch2 import PHONE_CSS, bg, OUT, chips
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

RED = "#C2263B"; RING = "#F97316"
src = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB")
c = src.crop((340, 4, 850, 56)); c = c.resize((c.width * 3, c.height * 3), Image.LANCZOS)
d = ImageDraw.Draw(c)
d.rounded_rectangle((3 * 418, 3 * 6, 3 * 500, 3 * 46), radius=24, outline=RING, width=8)
c.save(A + "crop_search_scan.png")
k = src.crop((216, 718, 650, 746)); k = k.resize((k.width * 3, k.height * 3), Image.LANCZOS)
k.save(A + "crop_shortcuts_search_add.png")

CSS = """<style>
.ba{display:flex;gap:22px;justify-content:center}
.bx{border-radius:26px;padding:22px 26px;width:440px;display:flex;gap:16px;align-items:flex-start}
</style>"""


def p_scan():
    inner = PHONE_CSS + CSS + header("RETAIL & MOBILE SHOPS", RED) + f'''
    <h1 data-qa="text">Last-minute gift rush?<span class="a">Scan it. Ring it. Next.</span></h1>
    <div class="sub" data-qa="text">Scan a barcode or press F2 to search,<br>Enter adds it to the sale.</div>
    <div class="visual" style="flex-direction:column;gap:24px">
      <div class="zoom" data-qa="mock" style="width:900px"><img class="qa-img" src="file://{A}crop_search_scan.png"></div>
      <div class="zoom" data-qa="mock" style="width:640px"><img class="qa-img" src="file://{A}crop_shortcuts_search_add.png"></div>
      <div class="ba">
        <div class="bx card" style="background:#FFF1F2"><div class="x"></div><div>
          <div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.25">Before</div>
          <div data-qa="text" style="font-size:24px;color:#4B5568;line-height:1.3">Hunting for items and<br>typing prices by hand</div></div></div>
        <div class="bx card" style="background:#ECFDF3"><div class="chk"></div><div>
          <div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.25">With MuffinPOS</div>
          <div data-qa="text" style="font-size:24px;color:#4B5568;line-height:1.3">Barcodes, SKUs and<br>variants ready to scan</div></div></div>
      </div>
      {chips(["Barcode scanners", "Receipt printers", "Cash drawers"])}
    </div>''' + footer()
    return page("feed", bg("#FFD2D8", "#CFE6FF", "#FFF3F4", "#FBFCFF"), RED, inner)


if __name__ == "__main__":
    name = "25_retail_scan_gift_rush"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_scan())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
