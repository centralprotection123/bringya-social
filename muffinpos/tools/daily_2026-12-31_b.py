"""Dec 31 17:00 Edmonton: Delivery / online orders - New Year's Eve orders, every status live. Zoom of the REAL companion-app
Fulfilment screen (Live pill, status chips Preparing / Ready / Picked up ringed, type chips) + zoom of its real order card
(#WEB-1795168973723, Delivery / Ready for rider / COD, CAD 10.16) + 3 status cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1231/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

PURPLE = "#7C3AED"; RING = "#F97316"
src = Image.open(A + "Screenshot_app_orders.png").convert("RGB")
X0, Y0, X1, Y1 = 20, 290, 990, 650
c = src.crop((X0, Y0, X1, Y1))
ImageDraw.Draw(c).rounded_rectangle([208 - X0, 424 - Y0, 880 - X0, 524 - Y0], radius=50, outline=RING, width=8)
c.save(A + "crop_orders_status_ring.png")
X0, Y0, X1, Y1 = 30, 668, 982, 996
src.crop((X0, Y0, X1, Y1)).save(A + "crop_orders_card.png")


def p_status():
    steps = [("Preparing", "Being made right now"), ("Ready", "Waiting for the rider"), ("Picked up", "Out for the drop")]
    k = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:12px 22px">
        <div data-qa="text" style="width:56px;height:56px;border-radius:50%;background:{PURPLE};color:#fff;font-weight:700;font-size:29px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.25;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3;white-space:nowrap">{b}</div></div></div>'''
                for n, (a, b) in zip("123", steps))
    inner = PHONE_CSS + header("DELIVERY &amp; ONLINE ORDERS", PURPLE) + f'''
    <h1 data-qa="text">Tonight's orders?<span class="a">Every status, live.</span></h1>
    <div class="sub" data-qa="text">New Year's Eve orders, live in the staff app:<br>filter Preparing, Ready or Picked up.</div>
    <div class="visual" style="flex-direction:column;gap:20px">
      <div class="zoom" data-qa="mock" style="width:780px"><img class="qa-img" src="file://{A}crop_orders_status_ring.png"></div>
      <div style="display:flex;gap:26px;align-items:center">
        <div class="zoom" data-qa="mock" style="width:470px"><img class="qa-img" src="file://{A}crop_orders_card.png"></div>
        <div style="display:flex;flex-direction:column;gap:14px;width:404px">{k}</div>
      </div>
    </div>''' + footer()
    return page("feed", bg("#DCCBFF", "#C9F2DD", "#F5F0FF", "#F4FFF8"), PURPLE, inner)


if __name__ == "__main__":
    name = "56_delivery_new_years_eve_status_live"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_status())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
