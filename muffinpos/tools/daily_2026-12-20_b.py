"""Dec 20 17:00 Edmonton: Retail & mobile shops – last Sunday before Christmas, gift returns season ahead.
Zoom of the REAL desktop POS sidebar MANAGE section (Inventory, Returns, Shift, This till) with an orange ring
on its real 'Returns' item + 3 check chips."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1220/")
from batch2 import PHONE_CSS, bg, OUT, chips
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

BLUE = "#1D4ED8"; RING = "#F97316"
sb = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB").crop((0, 440, 200, 606))
sb = sb.resize((sb.width * 3, sb.height * 3), Image.LANCZOS)
d = ImageDraw.Draw(sb)
d.rounded_rectangle((18, 174, 586, 274), radius=26, outline=RING, width=7)
sb.save(A + "crop_sidebar_returns.png")


def p_returns():
    inner = PHONE_CSS + header("RETAIL & MOBILE SHOPS", BLUE) + f'''
    <h1 data-qa="text">Gift returns coming?<span class="a">Right on the till.</span></h1>
    <div class="sub" data-qa="text">Open Returns from the MuffinPOS till menu,<br>right next to Inventory and Shift.</div>
    <div class="visual" style="flex-direction:column;gap:26px">
      <div class="zoom" data-qa="mock" style="width:540px;background:#0F2A1E"><img class="qa-img" src="file://{A}crop_sidebar_returns.png"></div>
      {chips(["Returns", "Stock counts", "Barcode checkout"])}
    </div>''' + footer()
    return page("feed", bg("#C9DCFF", "#C8F1DA", "#EEF4FF", "#FBFCFF"), BLUE, inner)


if __name__ == "__main__":
    name = "34_retail_gift_returns_sunday"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_returns())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
