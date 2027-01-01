"""Jan 2 10:00 Edmonton: Owners (all business types) - first Saturday of 2027, today vs last week. Zoom of the REAL
companion-app Owner overview Today card (CAD 55.54, 5 sales, avg CAD 11.11) with a ring on its real
'+CAD 8.75 vs same time last week' pill + zoom of its real 'Top items today' card + 3 check cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d0102/")
from batch2 import PHONE_CSS, bg, OUT, chips
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

TEAL = "#0F766E"; RING = "#F97316"
src = Image.open(A + "Screenshot_app_overview.png").convert("RGB")
c = src.crop((28, 290, 980, 716))
ImageDraw.Draw(c).rounded_rectangle([36, 290, 604, 388], radius=48, outline=RING, width=9)
c.save(A + "crop_overview_today_vsweek.png")
src.crop((38, 1565, 969, 1766)).save(A + "crop_overview_topitems.png")


def p_owner():
    cards = [("Today's total", "Sales and average sale"),
             ("vs last week", "Same time, last week"),
             ("Top items today", "What's selling now")]
    s = "".join(f'''<div class="card" style="padding:18px 22px;display:flex;flex-direction:column;gap:6px">
        <div style="display:flex;align-items:center;gap:12px"><div class="chk"></div>
        <div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.25;white-space:nowrap">{a}</div></div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3">{b}</div></div>''' for a, b in cards)
    inner = PHONE_CSS + header("OWNERS", TEAL) + f'''
    <h1 data-qa="text">First Saturday of 2027?<span class="a">Today vs last week.</span></h1>
    <div class="sub" data-qa="text">Today's sales next to the same time last week,<br>live in the MuffinPOS owner app.</div>
    <div class="visual" style="flex-direction:column;gap:22px">
      <div class="zoom" data-qa="mock" style="width:680px"><img class="qa-img" src="file://{A}crop_overview_today_vsweek.png"></div>
      {chips(["Today's total", "vs last week", "Top items"])}
      <div class="zoom" data-qa="mock" style="width:580px"><img class="qa-img" src="file://{A}crop_overview_topitems.png"></div>
    </div>''' + footer()
    return page("feed", bg("#B8EEE4", "#FFD9C7", "#ECFBF7", "#FFF9F5"), TEAL, inner)


if __name__ == "__main__":
    name = "59_owners_first_saturday_today_vs_last_week"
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
