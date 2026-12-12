"""Dec 13 (Sunday) Edmonton:
10:00 Restaurants & cafés – Sunday brunch rush: kitchen display steps (REAL KDS screenshot + 3 numbered step cards).
17:00 Delivery / online orders – delivery or pickup, one live list (REAL companion-app Fulfilment screen + 3 feature cards)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1213/")
from batch2 import PHONE_CSS, chips, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image

TEAL = "#0F766E"
PURPLE = "#6D28D9"

# top of the real Fulfilment screen (status bar to just below the order card)
Image.open(A + "Screenshot_app_orders.png").crop((0, 0, 1008, 1120)).save(A + "crop_app_orders_top.png")

STEP_CSS = """<style>
.steps{display:flex;gap:20px;justify-content:center}
.step{background:#fff;border-radius:24px;box-shadow:0 14px 34px rgba(11,30,64,.12);padding:20px 22px;width:262px;display:flex;align-items:center;gap:16px}
.num{width:52px;height:52px;border-radius:50%;color:#fff;font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center;flex:none}
.fcard{display:flex;align-items:center;gap:18px;padding:22px 24px}
</style>"""


def p_kds():
    steps = [("1", "Start", "preparing"), ("2", "Mark", "ready"), ("3", "Bump", "when done")]
    st = "".join(f'''<div class="step"><div class="num" style="background:{TEAL}">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:31px;line-height:1.3">{a}</div>
        <div data-qa="text" style="font-size:25px;color:#4B5568;line-height:1.3">{b}</div></div></div>''' for n, a, b in steps)
    inner = PHONE_CSS + STEP_CSS + header("RESTAURANTS & CAFÉS", TEAL) + f'''
    <h1 data-qa="text">Sunday brunch rush?<span class="a">Every ticket in view.</span></h1>
    <div class="sub" data-qa="text">Orders land on the kitchen display with a<br>timer on every ticket.</div>
    <div class="visual" style="flex-direction:column;gap:30px">
      <div class="mon" data-qa="mock" style="width:610px"><img class="qa-img" src="file://{A}Screenshot_kitchen_display.png"></div>
      <div class="steps">{st}</div>
    </div>''' + footer()
    return page("feed", bg("#B4EDE4", "#FFE3C2", "#E8F8F5", "#FAFDFC"), TEAL, inner)


def p_pickup():
    items = [("Live order list", "New online orders show up"), ("Delivery or pickup", "Filter by order type"),
             ("Status at a glance", "Preparing, ready, picked up")]
    rows = "".join(f'''<div class="card fcard"><div class="chk"></div><div>
        <div data-qa="text" style="font-weight:700;font-size:31px">{t}</div>
        <div data-qa="text" style="font-size:25px;color:#4B5568">{s}</div></div></div>''' for t, s in items)
    inner = PHONE_CSS + STEP_CSS + header("ONLINE ORDERS", "#7C3AED") + f'''
    <h1 data-qa="text">Delivery or pickup?<span class="a">One order list.</span></h1>
    <div class="sub" data-qa="text">Orders from your online store land in the<br>MuffinPOS staff app, ready to fulfil.</div>
    <div class="visual" style="gap:34px">
      <div class="zoom" data-qa="mock" style="width:380px"><img class="qa-img" src="file://{A}crop_app_orders_top.png"></div>
      <div style="display:flex;flex-direction:column;gap:18px;width:470px">{rows}</div>
    </div>''' + footer()
    return page("feed", bg("#DCCBFF", "#FFE3C2", "#F4EEFF", "#FCFAFF"), PURPLE, inner)


POSTS = [("19_restaurants_brunch_kds", p_kds), ("20_online_orders_pickup", p_pickup)]

if __name__ == "__main__":
    rep = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
            html = OUT + name + ".html"; open(html, "w").write(fn())
            pg.goto("file://" + html); pg.wait_for_timeout(400)
            rep[name] = pg.evaluate(QA_JS, False)
            png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
            pg.screenshot(path=png)
            Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
            pg.close()
        b.close()
    print(json.dumps(rep))
