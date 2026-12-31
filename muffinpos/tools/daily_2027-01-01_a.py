"""Jan 1 10:00 Edmonton: Retail & mobile shops - New Year's Day, fresh-start free-trial angle.
Wide zoom of the REAL desktop POS top bar (search F2 + scan, Downtown, OWNER01, All synced) + zoom of its real
'+ New sale' button (orange ring) + 3 check cards (Every feature / No card / Your Windows PC)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d0101/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

TEAL = "#0F766E"; RING = "#F97316"
src = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB")
X0, Y0, X1, Y1, K = 340, 6, 850, 54, 2.0
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
c.save(A + "crop_topbar_search_synced.png")
X0, Y0, X1, Y1, K = 1040, 10, 1142, 50, 2.6
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
c.save(A + "crop_all_synced.png")
X0, Y0, X1, Y1, K = 4, 62, 204, 116, 2.0
c = src.crop((X0, Y0, X1, Y1)); c = c.resize((int(c.width * K), int(c.height * K)), Image.LANCZOS)
ImageDraw.Draw(c).rounded_rectangle([(9 - X0) * K, (66 - Y0) * K, (197 - X0) * K, (110 - Y0) * K], radius=26, outline=RING, width=7)
c.save(A + "crop_new_sale.png")


def p_trial():
    cards = [("Every feature", "Unlocked for 30 days"), ("No card required", "Just sign up and start"),
             ("Your Windows PC", "And the printers you have")]
    k = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:16px 22px">
        <div class="chk"></div>
        <div><div data-qa="text" style="font-weight:700;font-size:28px;line-height:1.25;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3;white-space:nowrap">{b}</div></div></div>''' for a, b in cards)
    inner = PHONE_CSS + header("RETAIL &amp; MOBILE SHOPS", TEAL) + f'''
    <h1 data-qa="text">New year, new till?<span class="a">Try it free for 30 days.</span></h1>
    <div class="sub" data-qa="text">Start 2027 on the MuffinPOS till: barcode<br>checkout that keeps selling offline.</div>
    <div class="visual" style="flex-direction:column;gap:26px">
      <div class="zoom" data-qa="mock" style="width:952px"><img class="qa-img" src="file://{A}crop_topbar_search_synced.png"></div>
      <div style="display:flex;gap:26px;align-items:center">
        <div style="display:flex;flex-direction:column;gap:22px;align-items:center;width:440px">
          <div class="zoom" data-qa="mock" style="width:440px"><img class="qa-img" src="file://{A}crop_new_sale.png"></div>
          <div class="zoom" data-qa="mock" style="width:300px"><img class="qa-img" src="file://{A}crop_all_synced.png"></div>
        </div>
        <div style="display:flex;flex-direction:column;gap:14px;width:440px">{k}</div>
      </div>
    </div>''' + footer()
    return page("feed", bg("#B8F0E6", "#FFE6B8", "#EFFBF8", "#FFFCF5"), TEAL, inner)


if __name__ == "__main__":
    name = "57_retail_new_year_free_trial_new_sale"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_trial())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
