"""Dec 26 10:00 Edmonton: Retail & mobile shops - Boxing Day crowds, keep selling offline. Zoom of the REAL desktop POS
top bar (Downtown, OWNER01, 'All synced' pill ringed) + zoom of its real 'This till · All synced' card + 3 numbered steps."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1226/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

BLUE = "#1D4ED8"; RING = "#F97316"
X0, Y0, X1, Y1, K = 852, 6, 1196, 54, 2.6
src = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB")
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
ImageDraw.Draw(c).rounded_rectangle([(1040 - X0) * K, (10 - Y0) * K, (1141 - X0) * K, (49 - Y0) * K], radius=40, outline=RING, width=8)
c.save(A + "crop_topbar_synced.png")
X0, Y0, X1, Y1, K = 8, 644, 200, 702, 2.2
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
c.save(A + "crop_thistill_synced.png")


def p_offline():
    steps = [("1", "Wi-Fi drops", "Busy mall, shaky signal"), ("2", "Keep ringing sales", "The till keeps selling"),
             ("3", "It syncs itself", "When the network is back")]
    k = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:20px;padding:18px 24px">
        <div data-qa="text" style="width:58px;height:58px;border-radius:50%;background:{BLUE};color:#fff;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:30px;line-height:1.25;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-size:23px;color:#4B5568;line-height:1.3;white-space:nowrap">{b}</div></div></div>''' for n, a, b in steps)
    inner = PHONE_CSS + header("RETAIL &amp; MOBILE SHOPS", BLUE) + f'''
    <h1 data-qa="text">Boxing Day crowd?<span class="a">Keep selling offline.</span></h1>
    <div class="sub" data-qa="text">If the Wi-Fi drops, your MuffinPOS till keeps<br>selling and syncs when the network returns.</div>
    <div class="visual" style="flex-direction:column;gap:30px">
      <div class="zoom" data-qa="mock" style="width:920px"><img class="qa-img" src="file://{A}crop_topbar_synced.png"></div>
      <div style="display:flex;gap:28px;align-items:center;width:952px">
        <div class="zoom" data-qa="mock" style="width:400px"><img class="qa-img" src="file://{A}crop_thistill_synced.png"></div>
        <div style="display:flex;flex-direction:column;gap:16px;flex:1">{k}</div>
      </div>
    </div>''' + footer()
    return page("feed", bg("#BFD3FF", "#D4F3E2", "#EEF3FF", "#FBFCFF"), BLUE, inner)


if __name__ == "__main__":
    name = "45_retail_boxing_day_offline"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_offline())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
