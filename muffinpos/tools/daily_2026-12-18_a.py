"""Dec 18 10:00 Edmonton: Retail & mobile shops – last week before Christmas, keep best-sellers in stock.
Zoom card of the REAL companion-app Owner stat cards (orange ring on its real 'Low stock' card) + zoom of the REAL
desktop POS sidebar MANAGE section (Inventory, Returns, Shift, This till) + 3 check cards (stock counts, transfers, POs)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1218/")
from batch2 import PHONE_CSS, bg, OUT, chips
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

BLUE = "#1D4ED8"; RING = "#F97316"
ov = Image.open(A + "Screenshot_app_overview.png").convert("RGB").crop((20, 725, 990, 980))
d = ImageDraw.Draw(ov)
d.rounded_rectangle((648, 4, 958, 250), radius=34, outline=RING, width=8)
ov.save(A + "crop_overview_low_stock.png")
sb = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB").crop((0, 440, 200, 606))
sb = sb.resize((sb.width * 3, sb.height * 3), Image.LANCZOS)
d = ImageDraw.Draw(sb)
d.rounded_rectangle((18, 66, 586, 168), radius=26, outline=RING, width=7)
sb.save(A + "crop_sidebar_manage.png")

CSS = """<style>
.rows{display:flex;flex-direction:column;gap:14px;width:500px}
.row{display:flex;align-items:center;gap:18px;padding:16px 22px}
</style>"""


def p_stock():
    items = [("Stock counts", "Count shelves, fix the numbers"), ("Transfers", "Move stock between stores"),
             ("Purchase orders", "Reorder what's selling")]
    rows = "".join(f'''<div class="card row"><div class="chk"></div><div>
        <div data-qa="text" style="font-weight:700;font-size:29px">{t}</div>
        <div data-qa="text" style="font-size:23px;color:#4B5568">{s}</div></div></div>''' for t, s in items)
    inner = PHONE_CSS + CSS + header("RETAIL & MOBILE SHOPS", BLUE) + f'''
    <h1 data-qa="text">Best-sellers flying?<span class="a">Spot low stock early.</span></h1>
    <div class="sub" data-qa="text">See low stock in the owner app,<br>then restock from Inventory.</div>
    <div class="visual" style="flex-direction:column;gap:24px">
      <div class="zoom" data-qa="mock" style="width:760px"><img class="qa-img" src="file://{A}crop_overview_low_stock.png"></div>
      <div style="display:flex;gap:30px;align-items:center;justify-content:center">
        <div class="zoom" data-qa="mock" style="width:310px;background:#0F2A1E"><img class="qa-img" src="file://{A}crop_sidebar_manage.png"></div>
        <div class="rows">{rows}</div>
      </div>
    </div>''' + footer()
    return page("feed", bg("#C9DCFF", "#FFE0C7", "#EEF4FF", "#FBFCFF"), BLUE, inner)


if __name__ == "__main__":
    name = "29_retail_low_stock_holiday"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_stock())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
