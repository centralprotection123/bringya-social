"""Dec 17 17:00 Edmonton: Delivery / online orders – holiday online orders. Zoom of the REAL desktop POS sidebar
(highlight ring on its real 'Online 4' item) + zoom of the REAL companion-app Fulfilment order card (Delivery,
Ready for rider, COD) + chips."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1217/")
from batch2 import PHONE_CSS, bg, OUT, chips
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

PURPLE = "#6D28D9"; RING = "#F97316"
src = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB")
c = src.crop((0, 116, 207, 440)); c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS)
d = ImageDraw.Draw(c)
d.rounded_rectangle((2 * 8, 2 * (393 - 116), 2 * 200, 2 * (432 - 116)), radius=18, outline=RING, width=6)
c.save(A + "crop_sidebar_online.png")
Image.open(A + "Screenshot_app_orders.png").convert("RGB").crop((20, 660, 990, 1000)).save(A + "crop_fulfil_card.png")


def p_online():
    inner = PHONE_CSS + header("DELIVERY & ONLINE", PURPLE) + f'''
    <h1 data-qa="text">Holiday orders online?<span class="a">Right there on the till.</span></h1>
    <div class="sub" data-qa="text">Online orders show on the MuffinPOS till<br>and in the staff app, ready for the rider.</div>
    <div class="visual" style="flex-direction:column;gap:26px">
      <div style="display:flex;gap:30px;align-items:center;justify-content:center">
        <div class="zoom" data-qa="mock" style="width:330px"><img class="qa-img" src="file://{A}crop_sidebar_online.png"></div>
        <div class="zoom" data-qa="mock" style="width:560px"><img class="qa-img" src="file://{A}crop_fulfil_card.png"></div>
      </div>
      {chips(["Pickup", "Delivery", "Ready for rider"])}
    </div>''' + footer()
    return page("feed", bg("#DCCBFF", "#FFE0B8", "#F4EEFF", "#FFFBF5"), PURPLE, inner)


if __name__ == "__main__":
    name = "28_delivery_online_on_till"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_online())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
