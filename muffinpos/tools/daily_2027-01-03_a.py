"""Jan 3 10:00 Edmonton: Retail & mobile shops - first Sunday of 2027, checkout from the keyboard. Zoom of the REAL
desktop POS Shortcuts bar (F2 Search, arrows Browse, Enter Add, Esc Clear search, F4 Cart, F5 Park) + zoom of its real
totals with a ring on the real 'Charge CAD 66.61 F8' button + 3 numbered step cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d0103/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

BLUE = "#1D4ED8"; RING = "#F97316"
src = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB")
X0, Y0, X1, Y1, K = 212, 716, 768, 748, 1.6
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
c.save(A + "crop_shortcuts_bar.png")
X0, Y0, X1, Y1, K = 1022, 686, 1194, 744, 2.5
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
ImageDraw.Draw(c).rounded_rectangle([(1026 - X0) * K, (691 - Y0) * K, (1190 - X0) * K, (739 - Y0) * K], radius=28, outline=RING, width=8)
c.save(A + "crop_total_charge_f8.png")


def p_keys():
    steps = [("1", "F2 to search", "Or scan the barcode"), ("2", "Enter to add", "Straight to the cart"),
             ("3", "F8 to charge", "Card or cash, recorded")]
    k = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:20px 26px">
        <div data-qa="text" style="width:56px;height:56px;border-radius:50%;background:{BLUE};color:#fff;font-weight:700;font-size:29px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:31px;line-height:1.25;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-size:24px;color:#4B5568;line-height:1.3;white-space:nowrap">{b}</div></div></div>''' for n, a, b in steps)
    inner = PHONE_CSS + header("RETAIL &amp; MOBILE SHOPS", BLUE) + f'''
    <h1 data-qa="text">Long line at the till?<span class="a">Check out on the keys.</span></h1>
    <div class="sub" data-qa="text">Search, add, park and charge a sale from<br>the keyboard on the MuffinPOS till.</div>
    <div class="visual" style="flex-direction:column;gap:40px">
      <div class="zoom" data-qa="mock" style="width:950px"><img class="qa-img" src="file://{A}crop_shortcuts_bar.png"></div>
      <div style="display:flex;gap:26px;align-items:center">
        <div class="zoom" data-qa="mock" style="width:440px"><img class="qa-img" src="file://{A}crop_total_charge_f8.png"></div>
        <div style="display:flex;flex-direction:column;gap:14px;width:440px">{k}</div>
      </div>
    </div>''' + footer()
    return page("feed", bg("#C4D7FF", "#C9F2DA", "#EEF3FF", "#F7FDF9"), BLUE, inner)


if __name__ == "__main__":
    name = "61_retail_checkout_on_the_keys"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_keys())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
