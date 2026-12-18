"""Dec 19 10:00 Edmonton: Owners (all business types) – last Saturday before Christmas, away from the shop.
REAL companion-app Reports screen in a phone + zoom of its real period chips and 7-day total card
+ 3 check cards (Today / 7 or 30 days / Top items)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1219/")
from batch2 import PHONE_CSS, bg, OUT, phone
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image

TEAL = "#0F766E"
Image.open(A + "Screenshot_app_reports.png").convert("RGB").crop((0, 280, 1008, 730)).save(A + "crop_reports_top.png")


def p_owner():
    cards = [("Today, 7 or 30 days", "Switch the period in one tap"), ("Paid sales & tax", "The totals, already added up"),
             ("Top items", "See what's selling right now")]
    s = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:20px 22px">
        <div class="chk"></div><div><div data-qa="text" style="font-weight:700;font-size:30px;line-height:1.25">{a}</div>
        <div data-qa="text" style="font-size:23px;color:#4B5568;line-height:1.3">{b}</div></div></div>''' for a, b in cards)
    inner = PHONE_CSS + header("OWNERS", TEAL) + f'''
    <h1 data-qa="text">Away from the shop?<span class="a">Sales on your phone.</span></h1>
    <div class="sub" data-qa="text">Check your numbers from anywhere in<br>the MuffinPOS owner app.</div>
    <div class="visual" style="gap:34px">
      {phone("Screenshot_app_reports.png", 262)}
      <div style="display:flex;flex-direction:column;gap:18px;width:480px">
        <div class="zoom" data-qa="mock" style="width:480px"><img class="qa-img" src="file://{A}crop_reports_top.png"></div>
        {s}
      </div>
    </div>''' + footer()
    return page("feed", bg("#B4EADF", "#FFE2B8", "#ECFAF6", "#FBFDFC"), TEAL, inner)


if __name__ == "__main__":
    name = "31_owners_sales_on_phone_saturday"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_owner())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
