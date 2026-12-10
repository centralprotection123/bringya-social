"""Dec 11 17:00 Edmonton: Restaurants & cafés – 86 an item mid-rush (REAL desktop POS menu crop with '86 · Unavailable')."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1211/")
from batch2 import PHONE_CSS, chips, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image

Image.open(A + "Screenshot_desktop_POS.png").crop((214, 304, 846, 628)).save(A + "crop_menu_86.png")
ORANGE = "#C2410C"


def p_86():
    inner = PHONE_CSS + header("RESTAURANTS & CAFÉS", ORANGE) + f'''
    <h1 data-qa="text">Sold out mid-rush?<span class="a">86 it in seconds.</span></h1>
    <div class="sub" data-qa="text">Long-press a menu tile to mark it 86.<br>It shows as unavailable right on the till.</div>
    <div class="visual" style="flex-direction:column;gap:26px">
      <div class="zoom" data-qa="mock" style="width:860px"><img class="qa-img" src="file://{A}crop_menu_86.png"></div>
      {chips(["Long-press to 86", "Marked unavailable"])}
    </div>''' + footer()
    return page("feed", bg("#FFD8B0", "#FFE9A8", "#FFF2E6", "#FFFAF5"), ORANGE, inner)


if __name__ == "__main__":
    name = "16_restaurants_86_items"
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
