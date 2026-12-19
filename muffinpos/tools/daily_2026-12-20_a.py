"""Dec 20 10:00 Edmonton: Restaurants & cafés – last Sunday before Christmas, holiday brunch special requests.
Zoom card of the REAL desktop POS order panel (6 items, 'Tap a row for notes', Classic Burger 'Note: No onions' ringed)
+ 3 numbered step cards (Tap the row / Add the note / Send to kitchen F9)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1220/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

RED = "#B91C1C"; RING = "#F97316"
c = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB").crop((856, 196, 1200, 316))
c = c.resize((c.width * 3, c.height * 3), Image.LANCZOS)
d = ImageDraw.Draw(c)
d.rounded_rectangle((20, 82, 1010, 200), radius=26, outline=RING, width=7)
c.save(A + "crop_order_note.png")

STEP_CSS = """<style>
.steps{display:flex;gap:20px;justify-content:center}
.step{background:#fff;border-radius:24px;box-shadow:0 14px 34px rgba(11,30,64,.12);padding:22px 18px;width:262px;display:flex;flex-direction:column;align-items:center;gap:10px;text-align:center}
.num{width:52px;height:52px;border-radius:50%;color:#fff;font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center;flex:none}
</style>"""


def p_note():
    steps = [("1", "Tap the row", "on the order"), ("2", "Add a note", "like \"No onions\""), ("3", "Send it", "to the kitchen · F9")]
    st = "".join(f'''<div class="step"><div class="num" style="background:{RED}">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:30px;line-height:1.3">{a}</div>
        <div data-qa="text" style="font-size:24px;color:#4B5568;line-height:1.3">{b}</div></div></div>''' for n, a, b in steps)
    inner = PHONE_CSS + STEP_CSS + header("RESTAURANTS & CAFÉS", RED) + f'''
    <h1 data-qa="text">"No onions, please?"<span class="a">It's on the order.</span></h1>
    <div class="sub" data-qa="text">Holiday brunch requests go right on the<br>order line at the MuffinPOS till.</div>
    <div class="visual" style="flex-direction:column;gap:34px">
      <div class="zoom" data-qa="mock" style="width:800px"><img class="qa-img" src="file://{A}crop_order_note.png"></div>
      <div class="steps">{st}</div>
    </div>''' + footer()
    return page("feed", bg("#FFD0D0", "#CFF0DC", "#FFF1F0", "#FFFAF9"), RED, inner)


if __name__ == "__main__":
    name = "33_restaurants_brunch_order_notes"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_note())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
