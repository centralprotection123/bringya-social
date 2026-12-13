"""Dec 14 17:00 Edmonton: Retail & mobile shops – park & recall during the holiday shopping rush.
Zoom of the REAL desktop POS order panel (actions row + totals) with a highlight ring on its real Hold F5 / Recall F10
buttons, plus 3 key-cap step cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1214/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

BLUE = "#1D4ED8"; RING = "#F97316"

c = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB").crop((856, 492, 1200, 690))
c = c.resize((c.width * 3, c.height * 3), Image.LANCZOS)
d = ImageDraw.Draw(c)
d.rounded_rectangle((3 * 120, 3 * 3, 3 * 238, 3 * 56), radius=30, outline=RING, width=9)
c.save(A + "crop_order_hold_recall.png")

CSS = """<style>
.keys{display:flex;gap:20px;justify-content:center}
.key{background:#fff;border-radius:24px;box-shadow:0 14px 34px rgba(11,30,64,.12);padding:20px 20px;width:290px;display:flex;align-items:center;gap:16px}
.cap{min-width:74px;height:62px;border-radius:14px;background:#0B1E40;color:#fff;font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:inset 0 -5px 0 rgba(255,255,255,.18);padding:0 10px}
</style>"""


def p_park():
    keys = [("F5", "Hold", "park the sale"), ("Next", "Serve", "the next one"), ("F10", "Recall", "pick it up")]
    k = "".join(f'''<div class="key"><div class="cap" data-qa="text">{cap}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:30px;line-height:1.3">{a}</div>
        <div data-qa="text" style="font-size:23px;color:#4B5568;line-height:1.3">{b}</div></div></div>''' for cap, a, b in keys)
    inner = PHONE_CSS + CSS + header("RETAIL & MOBILE SHOPS", BLUE) + f'''
    <h1 data-qa="text">Forgot an item?<span class="a">Park it. Serve the next.</span></h1>
    <div class="sub" data-qa="text">Hold the sale on your MuffinPOS till, keep the<br>holiday line moving, then recall it.</div>
    <div class="visual" style="flex-direction:column;gap:30px">
      <div class="zoom" data-qa="mock" style="width:620px"><img class="qa-img" src="file://{A}crop_order_hold_recall.png"></div>
      <div class="keys">{k}</div>
    </div>''' + footer()
    return page("feed", bg("#BFD3FF", "#FFE1C7", "#EEF3FF", "#FBFCFF"), BLUE, inner)


if __name__ == "__main__":
    name = "22_retail_park_recall"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_park())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
