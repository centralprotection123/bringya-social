"""Dec 15 17:00 Edmonton: Delivery / online orders – cold-night deliveries. REAL companion-app order detail screen in a
phone + zoom of its real 'Claim this order' / 'Mark picked up' buttons + 2 chips."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1215/")
from batch2 import PHONE_CSS, bg, OUT, phone, chips
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image

PURPLE = "#6D28D9"
Image.open(A + "Screenshot_app_detail.png").convert("RGB").crop((0, 1060, 1008, 1830)).save(A + "crop_detail_actions.png")


def p_claim():
    steps = [("1", "Claim it", "the rider takes the order"), ("2", "Pick it up", "one tap at the counter")]
    s = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:18px 22px">
        <div data-qa="text" style="width:56px;height:56px;border-radius:50%;background:{PURPLE};color:#fff;font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:30px;line-height:1.25">{a}</div>
        <div data-qa="text" style="font-size:23px;color:#4B5568;line-height:1.3">{b}</div></div></div>''' for n, a, b in steps)
    inner = PHONE_CSS + header("DELIVERY", PURPLE) + f'''
    <h1 data-qa="text">Cold night, busy run?<span class="a">Claim it. Pick it up.</span></h1>
    <div class="sub" data-qa="text">Riders see the order, map and COD status<br>in the MuffinPOS staff app.</div>
    <div class="visual" style="gap:34px">
      {phone("Screenshot_app_detail.png", 262)}
      <div style="display:flex;flex-direction:column;gap:18px;width:470px">
        <div class="zoom" data-qa="mock" style="width:470px"><img class="qa-img" src="file://{A}crop_detail_actions.png"></div>
        {s}
      </div>
    </div>''' + footer()
    return page("feed", bg("#DCCBFF", "#CFE6FF", "#F4EEFF", "#FCFAFF"), PURPLE, inner)


if __name__ == "__main__":
    name = "24_delivery_claim_pickup"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_claim())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
