"""MuffinPOS posts built only from REAL screenshots (desktop POS, KDS, companion app). 1080x1350 + QA."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ.get("MP_OUT", "/home/claude/work/batch2/")
os.makedirs(OUT, exist_ok=True)

# crop of the real order panel from the desktop POS screenshot
Image.open(A + "Screenshot_desktop_POS.png").crop((856, 196, 1200, 750)).save(A + "crop_order_panel.png")

PHONE_CSS = """<style>
.phone{background:#0E1116;border-radius:46px;padding:11px;box-shadow:0 26px 54px rgba(11,30,64,.30);flex:none}
.phone img{display:block;width:100%;height:auto;border-radius:36px}
.chiprow{display:flex;gap:14px;justify-content:center;flex-wrap:wrap}
.chip{display:flex;align-items:center;gap:10px;background:#fff;border-radius:40px;padding:12px 20px;box-shadow:0 8px 20px rgba(11,30,64,.10)}
.chip .chk{width:34px;height:34px}
.chip .chk::after{left:12px;top:6px;width:8px;height:15px;border-width:0 4px 4px 0}
.zoom{background:#fff;border-radius:26px;padding:10px;box-shadow:0 26px 54px rgba(11,30,64,.22);flex:none}
.zoom img{display:block;width:100%;height:auto;border-radius:18px}
</style>"""


def chips(items):
    return '<div class="chiprow">' + "".join(
        f'<div class="chip"><div class="chk"></div><div data-qa="text" style="font-weight:700;font-size:30px;white-space:nowrap">{t}</div></div>'
        for t in items) + "</div>"


def phone(img, w):
    return f'<div class="phone" data-qa="mock" style="width:{w}px"><img class="qa-img" src="file://{A}{img}"></div>'


def bg(c1, c2, base1, base2):
    return f"radial-gradient(circle at 88% 6%, {c1} 0, transparent 42%), radial-gradient(circle at 4% 90%, {c2} 0, transparent 40%), linear-gradient({base1}, {base2})"


def p_retail_shortcuts():
    inner = PHONE_CSS + header("RETAIL & MOBILE SHOPS", "#2563EB") + f'''
    <h1 data-qa="text">Boxing Day lines?<span class="a">Ring them up faster.</span></h1>
    <div class="sub" data-qa="text">Search, hold, recall and charge a sale<br>straight from the keyboard.</div>
    <div class="visual" style="flex-direction:column;gap:26px">
      <div class="mon" data-qa="mock" style="width:720px"><img class="qa-img" src="file://{A}Screenshot_desktop_POS.png"></div>
      {chips(["Search · F2", "Hold · F5", "Charge · F8"])}
    </div>''' + footer()
    return page("feed", bg("#C9DCFF", "#FFE3C2", "#EEF4FF", "#FBFCFF"), "#1D4ED8", inner)


def p_owner_live():
    inner = PHONE_CSS + header("OWNER APP", GREEN) + f'''
    <h1 data-qa="text">Your sales.<span class="a">Live, anywhere.</span></h1>
    <div class="sub" data-qa="text">Today's sales, top items and low stock on<br>your phone, wherever you are.</div>
    <div class="visual" style="flex-direction:column;gap:26px">
      <div style="display:flex;gap:40px;justify-content:center">{phone("Screenshot_app_overview.png", 232)}{phone("Screenshot_app_reports.png", 232)}</div>
      {chips(["vs last week", "Top items", "Low-stock alerts"])}
    </div>''' + footer()
    return page("feed", bg("#B9EBCB", "#CFE2FF", "#E4F7EC", "#F6FCF8"), "#0E8444", inner)


def p_kitchen():
    inner = PHONE_CSS + header("RESTAURANTS & CAFÉS", GREEN) + f'''
    <h1 data-qa="text">Lost tickets?<span class="a">Not anymore.</span></h1>
    <div class="sub" data-qa="text">Waiters fire orders from the table and they<br>land on the kitchen screen instantly.</div>
    <div class="visual" style="flex-direction:column;gap:26px">
      <div style="display:flex;gap:26px;align-items:center;justify-content:center">
        {phone("Screenshot_app_tables.png", 178)}
        <div class="mon" data-qa="mock" style="width:610px"><img class="qa-img" src="file://{A}Screenshot_kitchen_display.png"></div>
      </div>
      {chips(["Start · Ready · Bump", "Ticket timers"])}
    </div>''' + footer()
    return page("feed", bg("#FFD8B0", "#C8F1DA", "#FFF2E6", "#FFFAF5"), "#C2410C", inner)


def p_checkout_panel():
    items = [("Line discounts", "e.g. 10% off one item"), ("Coupons", "Applied at checkout"),
             ("Tax worked out", "Shown on every order"), ("Cash rounding", "Exact change, faster")]
    rows = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:20px 24px">
        <div class="chk"></div><div><div data-qa="text" style="font-weight:700;font-size:31px">{t}</div>
        <div data-qa="text" style="font-size:25px;color:#4B5568">{s}</div></div></div>''' for t, s in items)
    inner = PHONE_CSS + header("RETAIL & MOBILE SHOPS", "#2563EB") + f'''
    <h1 data-qa="text">Discounts? Tax?<span class="a">Handled at the till.</span></h1>
    <div class="sub" data-qa="text">Every order shows items, discounts, tax<br>and the total before you charge.</div>
    <div class="visual" style="gap:34px">
      <div style="display:flex;flex-direction:column;gap:16px;width:470px">{rows}</div>
      <div class="zoom" data-qa="mock" style="width:370px"><img class="qa-img" src="file://{A}crop_order_panel.png"></div>
    </div>''' + footer()
    return page("feed", bg("#C9DCFF", "#D4F3E2", "#EEF4FF", "#FBFCFF"), "#1D4ED8", inner)


def p_delivery():
    inner = PHONE_CSS + header("DELIVERY", "#7C3AED") + f'''
    <h1 data-qa="text">Online orders,<span class="a">delivered right.</span></h1>
    <div class="sub" data-qa="text">Riders see every order ready for pickup,<br>with the map, a call button and COD status.</div>
    <div class="visual" style="flex-direction:column;gap:26px">
      <div style="display:flex;gap:40px;justify-content:center">{phone("Screenshot_app_orders.png", 232)}{phone("Screenshot_app_detail.png", 232)}</div>
      {chips(["Ready for rider", "Map & call", "COD status"])}
    </div>''' + footer()
    return page("feed", bg("#DCCBFF", "#C9E6FF", "#F4EEFF", "#FCFAFF"), "#6D28D9", inner)


POSTS = [("08_retail_shortcuts", p_retail_shortcuts), ("09_owner_live", p_owner_live), ("10_restaurants_kitchen", p_kitchen),
         ("11_retail_checkout", p_checkout_panel), ("12_delivery_riders", p_delivery)]

if __name__ == "__main__":
    rep = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
            html = OUT + name + ".html"
            open(html, "w").write(fn())
            pg.goto("file://" + html); pg.wait_for_timeout(400)
            rep[name] = pg.evaluate(QA_JS, False)
            png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
            pg.screenshot(path=png)
            Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
            pg.close()
        b.close()
    print(json.dumps(rep, indent=1))
