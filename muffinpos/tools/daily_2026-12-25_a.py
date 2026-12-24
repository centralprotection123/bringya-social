"""Dec 25 10:00 Edmonton: Owners (all business types) - Christmas Day off. Zoom of the REAL companion-app Reports
period chips with a ring on its real 'Yesterday' chip + zoom of its real Top items card + 3 check cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1225/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

RED = "#B42318"; RING = "#F97316"
src = Image.open(A + "Screenshot_app_reports.png").convert("RGB")
c = src.crop((0, 280, 1008, 400))
ImageDraw.Draw(c).rounded_rectangle([206, 8, 448, 112], radius=50, outline=RING, width=8)
c.save(A + "crop_reports_chips_yesterday.png")
src.crop((30, 1300, 978, 1990)).save(A + "crop_reports_top_items.png")


def p_owner():
    cards = [("Yesterday's total", "See how Christmas Eve went"),
             ("Top items", "What sold, and how many"),
             ("Paid sales &amp; tax", "Already added up for you")]
    s = "".join(f'''<div class="card" style="padding:20px 22px;display:flex;flex-direction:column;gap:6px">
        <div style="display:flex;align-items:center;gap:12px"><div class="chk"></div>
        <div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.25;white-space:nowrap">{a}</div></div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3">{b}</div></div>''' for a, b in cards)
    inner = PHONE_CSS + header("OWNERS", RED) + f'''
    <h1 data-qa="text">Christmas Day off?<span class="a">Yesterday, in one tap.</span></h1>
    <div class="sub" data-qa="text">Enjoy the day. Your numbers wait for you<br>in the MuffinPOS owner app.</div>
    <div class="visual" style="flex-direction:column;gap:24px">
      <div class="zoom" data-qa="mock" style="width:900px"><img class="qa-img" src="file://{A}crop_reports_chips_yesterday.png"></div>
      <div style="display:flex;gap:26px;align-items:center">
        <div class="zoom" data-qa="mock" style="width:470px"><img class="qa-img" src="file://{A}crop_reports_top_items.png"></div>
        <div style="display:flex;flex-direction:column;gap:16px;width:404px">{s}</div>
      </div>
    </div>''' + footer()
    return page("feed", bg("#FFD0CC", "#C4EFD3", "#FFF4F2", "#F6FCF8"), RED, inner)


if __name__ == "__main__":
    name = "43_owners_christmas_day_yesterday"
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
