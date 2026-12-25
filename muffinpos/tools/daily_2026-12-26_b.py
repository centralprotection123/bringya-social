"""Dec 26 17:00 Edmonton: Restaurants & cafés - hockey night crowd (Canada's opener in Edmonton), sold out? 86 it.
Zoom of the REAL desktop POS menu row with its real 'Herb Roast Chicken · 86 · Unavailable' tile ringed + 3 check cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1226/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

ORANGE = "#C2410C"; RING = "#F97316"
src = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB")
X0, Y0, X1, Y1, K = 370, 466, 690, 628, 2.6
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
ImageDraw.Draw(c).rounded_rectangle([(377 - X0) * K, (471 - Y0) * K, (527 - X0) * K, (623 - Y0) * K], radius=36, outline=RING, width=9)
c.save(A + "crop_86_tile.png")
X0, Y0, X1, Y1, K = 690, 122, 848, 150, 3.2
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
c.save(A + "crop_86_hint.png")


def p_86():
    items = [("Long-press", "Any menu tile"), ("Marked 86", "Shows Unavailable"), ("Price crossed", "Clear at a glance")]
    k = "".join(f'''<div class="card" style="flex:1;padding:22px 20px;display:flex;flex-direction:column;gap:10px">
        <div style="display:flex;align-items:center;gap:12px"><div class="chk"></div>
        <div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.3;white-space:nowrap">{a}</div></div>
        <div data-qa="text" style="font-size:23px;color:#4B5568;line-height:1.3;white-space:nowrap">{b}</div></div>''' for a, b in items)
    inner = PHONE_CSS + header("RESTAURANTS &amp; CAFÉS", ORANGE) + f'''
    <h1 data-qa="text">Hockey night crowd?<span class="a">Sold out? 86 it.</span></h1>
    <div class="sub" data-qa="text">Long-press a tile on your MuffinPOS till<br>and it shows as unavailable right away.</div>
    <div class="visual" style="flex-direction:column;gap:34px">
      <div class="zoom" data-qa="mock" style="width:740px"><img class="qa-img" src="file://{A}crop_86_tile.png"></div>
      <div style="display:flex;gap:20px;width:952px">{k}</div>
    </div>''' + footer()
    return page("feed", bg("#FFD3B0", "#CFE2FF", "#FFF2E6", "#FFFAF5"), ORANGE, inner)


if __name__ == "__main__":
    name = "46_restaurants_hockey_night_86"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_86())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
