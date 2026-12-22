"""Dec 23 17:00 Edmonton: Delivery / online orders - two days to Christmas, busy delivery night. Zoom of the REAL
companion-app order detail (order number, directions + call buttons, Edmonton map with the Drop pin, Delivery / Ready
for rider / COD unpaid tags) with a ring on its real Drop pin + 3 check cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1223/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

PURPLE = "#6D28D9"; RING = "#F97316"
c = Image.open(A + "Screenshot_app_detail.png").convert("RGB").crop((0, 150, 1008, 1150))
ImageDraw.Draw(c).ellipse([502 - 88, 705 - 150 - 78, 502 + 88, 705 - 150 + 98], outline=RING, width=9)
c.save(A + "crop_detail_map_drop.png")


def p_map():
    items = [("Drop on the map", "Right on the delivery order"),
             ("Directions &amp; call", "One tap from the order"),
             ("COD at a glance", "Paid or unpaid, on the tag")]
    k = "".join(f'''<div class="card" style="padding:22px 22px;display:flex;flex-direction:column;gap:8px">
        <div style="display:flex;align-items:center;gap:12px"><div class="chk"></div>
        <div data-qa="text" style="font-weight:700;font-size:29px;line-height:1.25;white-space:nowrap">{a}</div></div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3">{b}</div></div>''' for a, b in items)
    inner = PHONE_CSS + header("DELIVERY &amp; ONLINE", PURPLE) + f'''
    <h1 data-qa="text">Christmas rush?<span class="a">Riders see every drop.</span></h1>
    <div class="sub" data-qa="text">Each delivery order in the MuffinPOS staff app<br>shows the drop, directions and a call button.</div>
    <div class="visual" style="gap:28px">
      <div class="zoom" data-qa="mock" style="width:540px"><img class="qa-img" src="file://{A}crop_detail_map_drop.png"></div>
      <div style="display:flex;flex-direction:column;gap:18px;width:400px">{k}</div>
    </div>''' + footer()
    return page("feed", bg("#DCCBFF", "#FFE0B8", "#F4EEFF", "#FFFBF5"), PURPLE, inner)


if __name__ == "__main__":
    name = "40_delivery_christmas_drop_map"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_map())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
