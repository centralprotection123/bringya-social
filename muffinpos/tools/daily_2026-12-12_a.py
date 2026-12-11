"""Dec 12 10:00 Edmonton: Retail & mobile shops – keep selling offline (REAL desktop POS + zoom of its real 'All synced' status)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1212/")
from batch2 import PHONE_CSS, chips, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image

Image.open(A + "Screenshot_desktop_POS.png").crop((1036, 8, 1146, 52)).save(A + "crop_all_synced.png")
BLUE = "#1D4ED8"


def p_offline():
    inner = PHONE_CSS + header("RETAIL & MOBILE SHOPS", "#2563EB") + f'''
    <h1 data-qa="text">Shaky Wi-Fi?<span class="a">Sales keep going.</span></h1>
    <div class="sub" data-qa="text">MuffinPOS keeps selling offline and syncs<br>when the network returns.</div>
    <div class="visual" style="flex-direction:column;gap:30px">
      <div style="position:relative;width:820px">
        <div class="mon" data-qa="mock" style="width:820px"><img class="qa-img" src="file://{A}Screenshot_desktop_POS.png"></div>
        <div class="zoom" data-qa="mock" style="position:absolute;right:-36px;top:84px;width:236px;border:4px solid {GREEN}"><img class="qa-img" src="file://{A}crop_all_synced.png"></div>
      </div>
      {chips(["Sells offline", "Syncs when back online"])}
    </div>''' + footer()
    return page("feed", bg("#C9DCFF", "#D4F3E2", "#EEF4FF", "#FBFCFF"), BLUE, inner)


if __name__ == "__main__":
    name = "17_retail_offline_sync"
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
