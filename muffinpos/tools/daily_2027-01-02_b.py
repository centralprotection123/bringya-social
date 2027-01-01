"""Jan 2 17:00 Edmonton: Delivery / online orders - Saturday night, cash on delivery tagged on the order. Zoom of the REAL
companion-app order detail tags row (Delivery / Ready for rider / COD unpaid ringed, CAD 10.16) + zoom of its real
demo customer card (location + call) + 3 numbered step cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d0102/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

PURPLE = "#7C3AED"; RING = "#F97316"
src = Image.open(A + "Screenshot_app_detail.png").convert("RGB")
X0, Y0, X1, Y1 = 24, 1056, 984, 1232
c = src.crop((X0, Y0, X1, Y1))
ImageDraw.Draw(c).rounded_rectangle([478 - X0, 1064 - Y0, 708 - X0, 1142 - Y0], radius=38, outline=RING, width=8)
c.save(A + "crop_detail_tags_cod.png")
src.crop((30, 1248, 978, 1542)).save(A + "crop_detail_customer.png")


def p_cod():
    steps = [("See COD unpaid", "Tagged on the order"), ("Call the customer", "Right from the order"), ("Mark picked up", "When it heads out")]
    k = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:12px 22px">
        <div data-qa="text" style="width:56px;height:56px;border-radius:50%;background:{PURPLE};color:#fff;font-weight:700;font-size:29px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.25;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3;white-space:nowrap">{b}</div></div></div>'''
                for n, (a, b) in zip("123", steps))
    inner = PHONE_CSS + header("DELIVERY &amp; ONLINE ORDERS", PURPLE) + f'''
    <h1 data-qa="text">Cash on delivery?<span class="a">It's on the order.</span></h1>
    <div class="sub" data-qa="text">Riders see COD unpaid and the total on the<br>order in the MuffinPOS staff app.</div>
    <div class="visual" style="flex-direction:column;gap:22px">
      <div class="zoom" data-qa="mock" style="width:840px"><img class="qa-img" src="file://{A}crop_detail_tags_cod.png"></div>
      <div style="display:flex;gap:26px;align-items:center">
        <div class="zoom" data-qa="mock" style="width:470px"><img class="qa-img" src="file://{A}crop_detail_customer.png"></div>
        <div style="display:flex;flex-direction:column;gap:14px;width:404px">{k}</div>
      </div>
    </div>''' + footer()
    return page("feed", bg("#DCCBFF", "#FFE7A8", "#F5F0FF", "#FFFCF3"), PURPLE, inner)


if __name__ == "__main__":
    name = "60_delivery_saturday_cod_on_the_order"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_cod())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
