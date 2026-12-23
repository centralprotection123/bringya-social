"""Dec 24 10:00 Edmonton: Retail & mobile shops - Christmas Eve discounts. Zoom of the REAL desktop POS action row and
totals (CAD 5.00 off / Coupon buttons, Line discounts -CAD 0.50) with a ring on its real discount buttons + 3 check cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1224/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

BLUE = "#1D4ED8"; RING = "#F97316"; X0, Y0, X1, Y1, K = 854, 496, 1200, 624, 3
c = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB").crop((X0, Y0, X1, Y1))
c = c.resize((c.width * K, c.height * K), Image.LANCZOS)
ImageDraw.Draw(c).rounded_rectangle([(855 - X0) * K, (499 - Y0) * K, (988 - X0) * K, (547 - Y0) * K], radius=30, outline=RING, width=9)
c.save(A + "crop_discount_buttons.png")


def p_disc():
    items = [("Amount off", "Like CAD 5.00 off"), ("Coupons", "Right on the till"), ("Line discounts", "Shown in the total")]
    k = "".join(f'''<div class="card" style="flex:1;padding:22px 20px;display:flex;flex-direction:column;gap:10px">
        <div style="display:flex;align-items:center;gap:12px"><div class="chk"></div>
        <div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.3;white-space:nowrap">{a}</div></div>
        <div data-qa="text" style="font-size:23px;color:#4B5568;line-height:1.3">{b}</div></div>''' for a, b in items)
    inner = PHONE_CSS + header("RETAIL &amp; MOBILE SHOPS", BLUE) + f'''
    <h1 data-qa="text">Christmas Eve deal?<span class="a">Discount it in a tap.</span></h1>
    <div class="sub" data-qa="text">Amount off and coupons sit right on your<br>MuffinPOS till. Tax and totals update for you.</div>
    <div class="visual" style="flex-direction:column;gap:32px">
      <div class="zoom" data-qa="mock" style="width:900px"><img class="qa-img" src="file://{A}crop_discount_buttons.png"></div>
      <div style="display:flex;gap:20px;width:952px">{k}</div>
    </div>''' + footer()
    return page("feed", bg("#BFD3FF", "#FFD9D2", "#EEF3FF", "#FBFCFF"), BLUE, inner)


if __name__ == "__main__":
    name = "41_retail_christmas_eve_discount"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_disc())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
