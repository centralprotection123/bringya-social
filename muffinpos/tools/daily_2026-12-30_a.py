"""Dec 30 10:00 Edmonton: Retail & mobile shops - New Year's Eve shopping lines. Zoom of the REAL desktop POS action
row (ring on its real Hold F5 + Recall F10) + zoom of its real order lines + 3 numbered step cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1230/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

BLUE = "#1D4ED8"; RING = "#F97316"
src = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB")
X0, Y0, X1, Y1, K = 856, 498, 1200, 550, 2.6
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
ImageDraw.Draw(c).rounded_rectangle([(984 - X0) * K, (502 - Y0) * K, (1090 - X0) * K, (546 - Y0) * K], radius=26, outline=RING, width=7)
c.save(A + "crop_actions_hold_recall.png")
X0, Y0, X1, Y1, K = 856, 200, 1200, 400, 1.5
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
c.save(A + "crop_order_lines.png")


def p_park():
    steps = [("1", "Hold the sale", "F5 parks it on the till"), ("2", "Serve the next one", "Keep the line moving"),
             ("3", "Recall it", "F10 brings it right back")]
    k = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:14px 22px">
        <div data-qa="text" style="width:56px;height:56px;border-radius:50%;background:{BLUE};color:#fff;font-weight:700;font-size:29px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.25;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3;white-space:nowrap">{b}</div></div></div>''' for n, a, b in steps)
    inner = PHONE_CSS + header("RETAIL &amp; MOBILE SHOPS", BLUE) + f'''
    <h1 data-qa="text">Forgot something?<span class="a">Park it. Serve the next.</span></h1>
    <div class="sub" data-qa="text">New Year's Eve shopping lines move on the<br>MuffinPOS till: hold a sale, then recall it.</div>
    <div class="visual" style="flex-direction:column;gap:24px">
      <div class="zoom" data-qa="mock" style="width:900px"><img class="qa-img" src="file://{A}crop_actions_hold_recall.png"></div>
      <div style="display:flex;gap:26px;align-items:center">
        <div class="zoom" data-qa="mock" style="width:470px"><img class="qa-img" src="file://{A}crop_order_lines.png"></div>
        <div style="display:flex;flex-direction:column;gap:14px;width:404px">{k}</div>
      </div>
    </div>''' + footer()
    return page("feed", bg("#C4D7FF", "#FFE0C2", "#EEF3FF", "#FFFBF7"), BLUE, inner)


if __name__ == "__main__":
    name = "53_retail_new_year_lines_hold_recall"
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
