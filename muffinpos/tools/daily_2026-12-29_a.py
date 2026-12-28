"""Dec 29 10:00 Edmonton: Owners (all business types) - New Year's prep. Zoom of the REAL companion-app Owner overview
tiles (Open tills / Online waiting / Low stock) with a ring on its real 'Low stock' tile + zoom of its real Today card
+ 3 check cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1229/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

GOLD = "#A15C07"; RING = "#F97316"
src = Image.open(A + "Screenshot_app_overview.png").convert("RGB")
c = src.crop((20, 720, 988, 985))
ImageDraw.Draw(c).rounded_rectangle([645, 6, 961, 259], radius=40, outline=RING, width=9)
c.save(A + "crop_overview_tiles_lowstock.png")
src.crop((28, 290, 980, 716)).save(A + "crop_overview_today.png")


def p_owner():
    cards = [("Low stock", "Restock before the big night"),
             ("Open tills", "See which registers are open"),
             ("Online waiting", "Orders still to fill")]
    s = "".join(f'''<div class="card" style="padding:20px 22px;display:flex;flex-direction:column;gap:6px">
        <div style="display:flex;align-items:center;gap:12px"><div class="chk"></div>
        <div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.25;white-space:nowrap">{a}</div></div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3">{b}</div></div>''' for a, b in cards)
    inner = PHONE_CSS + header("OWNERS", GOLD) + f'''
    <h1 data-qa="text">New Year's prep?<span class="a">Low stock, at a glance.</span></h1>
    <div class="sub" data-qa="text">Low stock, open tills and online orders,<br>live in the MuffinPOS owner app.</div>
    <div class="visual" style="flex-direction:column;gap:24px">
      <div class="zoom" data-qa="mock" style="width:840px"><img class="qa-img" src="file://{A}crop_overview_tiles_lowstock.png"></div>
      <div style="display:flex;gap:26px;align-items:center">
        <div class="zoom" data-qa="mock" style="width:470px"><img class="qa-img" src="file://{A}crop_overview_today.png"></div>
        <div style="display:flex;flex-direction:column;gap:16px;width:404px">{s}</div>
      </div>
    </div>''' + footer()
    return page("feed", bg("#FFE3A8", "#C9E4FF", "#FFF8EA", "#F7FAFF"), GOLD, inner)


if __name__ == "__main__":
    name = "51_owners_new_year_prep_low_stock"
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
