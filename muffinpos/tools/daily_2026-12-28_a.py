"""Dec 28 10:00 Edmonton: Retail & mobile shops - Boxing Week Monday, long shifts. Zoom of the REAL desktop POS sidebar
(Shift + This till, orange ring on its real 'Shift' item) + zoom of its real top bar staff code (Downtown, OWNER01)
+ 3 numbered step cards (Open the register / Sell all shift / Close with a Z report)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1228/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

BLUE = "#1D4ED8"; RING = "#F97316"
src = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB")
X0, Y0, X1, Y1, K = 0, 532, 198, 608, 3
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
ImageDraw.Draw(c).rounded_rectangle([(10 - X0) * K, (536 - Y0) * K, (196 - X0) * K, (570 - Y0) * K], radius=24, outline=RING, width=7)
c.save(A + "crop_sidebar_shift.png")
X0, Y0, X1, Y1, K = 852, 10, 1022, 50, 2.6
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
c.save(A + "crop_topbar_staff.png")


def p_shift():
    steps = [("1", "Open the register", "Start the shift at the till"), ("2", "Sell all shift", "Every sale on one register"),
             ("3", "Close with a Z report", "X & Z reports when you're done")]
    k = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:20px;padding:12px 24px">
        <div data-qa="text" style="width:58px;height:58px;border-radius:50%;background:{BLUE};color:#fff;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:30px;line-height:1.25;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-size:23px;color:#4B5568;line-height:1.3;white-space:nowrap">{b}</div></div></div>''' for n, a, b in steps)
    inner = PHONE_CSS + header("RETAIL &amp; MOBILE SHOPS", BLUE) + f'''
    <h1 data-qa="text">Boxing Week shifts?<span class="a">Close out clean.</span></h1>
    <div class="sub" data-qa="text">Open and close the register on your MuffinPOS<br>till, with X &amp; Z reports for every shift.</div>
    <div class="visual" style="flex-direction:column;gap:22px">
      <div style="display:flex;gap:26px;align-items:center">
        <div class="zoom" data-qa="mock" style="width:470px;background:#0F2A1E"><img class="qa-img" src="file://{A}crop_sidebar_shift.png"></div>
        <div class="zoom" data-qa="mock" style="width:400px"><img class="qa-img" src="file://{A}crop_topbar_staff.png"></div>
      </div>
      <div style="display:flex;flex-direction:column;gap:12px;width:640px">{k}</div>
    </div>''' + footer()
    return page("feed", bg("#C4D7FF", "#D2F4E1", "#EEF3FF", "#FBFCFF"), BLUE, inner)


if __name__ == "__main__":
    name = "49_retail_boxing_week_shift_z_report"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_shift())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
