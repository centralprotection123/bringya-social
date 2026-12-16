"""Dec 17 10:00 Edmonton: Restaurants & cafés – holiday group dinners. REAL companion-app waiter Tables screen in a phone
+ zoom of its real 'Walk-in / Takeout (no table)' button + 3 feature cards (pick a table / walk-in or takeout / fire to kitchen)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1217/")
from batch2 import PHONE_CSS, bg, OUT, phone
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image

RED = "#B91C3B"
Image.open(A + "Screenshot_app_tables.png").convert("RGB").crop((0, 560, 1008, 1000)).save(A + "crop_tables_top.png")


def p_tables():
    cards = [("Pick the table", "Table, Window, Booth, Patio, Bar"), ("No table? No problem", "Walk-in or takeout in one tap"),
             ("Fire to the kitchen", "Straight from the waiter app")]
    s = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:20px 22px">
        <div class="chk"></div><div><div data-qa="text" style="font-weight:700;font-size:30px;line-height:1.25">{a}</div>
        <div data-qa="text" style="font-size:23px;color:#4B5568;line-height:1.3">{b}</div></div></div>''' for a, b in cards)
    inner = PHONE_CSS + header("RESTAURANTS & CAFÉS", RED) + f'''
    <h1 data-qa="text">Holiday group in?<span class="a">Seat them in one tap.</span></h1>
    <div class="sub" data-qa="text">Waiters see every table in the MuffinPOS<br>staff app and start the order right there.</div>
    <div class="visual" style="gap:34px">
      {phone("Screenshot_app_tables.png", 262)}
      <div style="display:flex;flex-direction:column;gap:18px;width:480px">
        <div class="zoom" data-qa="mock" style="width:480px"><img class="qa-img" src="file://{A}crop_tables_top.png"></div>
        {s}
      </div>
    </div>''' + footer()
    return page("feed", bg("#FFD0D8", "#C8F1DA", "#FFF4F5", "#F7FCF9"), RED, inner)


if __name__ == "__main__":
    name = "27_restaurants_tables_holiday_group"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_tables())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
