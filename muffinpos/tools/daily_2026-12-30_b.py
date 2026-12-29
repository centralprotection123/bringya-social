"""Dec 30 17:00 Edmonton: Restaurants & cafes - dinner rush the night before New Year's Eve. Zoom of the REAL kitchen
display top row of tickets (station label + minutes on each) + zoom of its real 'All stations / Live' bar + 3 check cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1230/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

RED = "#C2410C"; RING = "#F97316"
src = Image.open(A + "Screenshot_kitchen_display.png").convert("RGB")
X0, Y0, X1, Y1, K = 122, 44, 506, 166, 2.3
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
d = ImageDraw.Draw(c)
for x0, y0, x1, y1 in [(128, 71, 214, 85), (255, 79, 341, 93), (382, 63, 468, 77)]:
    d.rounded_rectangle([(x0 - X0) * K, (y0 - Y0) * K, (x1 - X0) * K, (y1 - Y0) * K], radius=14, outline=RING, width=5)
c.save(A + "crop_kds_tickets_row.png")



def p_kds():
    cards = [("Station", "Grill, bar, cold or pastry"),
             ("Minutes", "See who's been waiting"),
             ("All stations", "Live on one screen")]
    s = "".join(f'''<div class="card" style="width:300px;box-sizing:border-box;padding:18px 20px;display:flex;flex-direction:column;gap:6px">
        <div style="display:flex;align-items:center;gap:12px"><div class="chk"></div>
        <div data-qa="text" style="font-weight:700;font-size:27px;line-height:1.25;white-space:nowrap">{a}</div></div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3;">{b}</div></div>''' for a, b in cards)
    inner = PHONE_CSS + header("RESTAURANTS &amp; CAF&Eacute;S", RED) + f'''
    <h1 data-qa="text">Dinner rush tonight?<span class="a">Know every station.</span></h1>
    <div class="sub" data-qa="text">Each ticket on the MuffinPOS kitchen display<br>shows its station and its minutes waiting.</div>
    <div class="visual" style="flex-direction:column;gap:24px">
      <div class="zoom" data-qa="mock" style="width:930px"><img class="qa-img" src="file://{A}crop_kds_tickets_row.png"></div>
      <div style="display:flex;gap:18px">{s}</div>
    </div>''' + footer()
    return page("feed", bg("#FFD2BE", "#D2F4E1", "#FFF3EC", "#F7FCF9"), RED, inner)


if __name__ == "__main__":
    name = "54_restaurants_dinner_rush_kds_stations"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_kds())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
