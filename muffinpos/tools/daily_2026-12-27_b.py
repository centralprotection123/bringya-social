"""Dec 27 17:00 Edmonton: Delivery / online orders - Sunday night orders: claim it, pick it up. Zoom of the REAL companion-app
order detail (tags, customer card, 'Claim this order' ringed, 'Mark picked up', 'Back to list') + 3 numbered steps."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1227/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

PURPLE = "#7C3AED"; RING = "#F97316"
X0, Y0, X1, Y1 = 0, 1040, 1008, 1960
src = Image.open(A + "Screenshot_app_detail.png").convert("RGB")
c = src.crop((X0, Y0, X1, Y1))
ImageDraw.Draw(c).rounded_rectangle([22, 1562 - Y0, 986, 1697 - Y0], radius=34, outline=RING, width=9)
c.save(A + "crop_detail_claim_ring.png")


def p_claim():
    steps = [("1", "Claim this order", "The rider takes it in one tap"),
             ("2", "Mark picked up", "When it leaves the counter"),
             ("3", "Back to list", "On to the next drop")]
    k = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:20px 22px">
        <div data-qa="text" style="width:58px;height:58px;border-radius:50%;background:{PURPLE};color:#fff;font-weight:700;font-size:30px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:30px;line-height:1.25;white-space:nowrap">{a}</div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3;white-space:nowrap">{b}</div></div></div>''' for n, a, b in steps)
    inner = PHONE_CSS + header("DELIVERY &amp; ONLINE ORDERS", PURPLE) + f'''
    <h1 data-qa="text">Sunday night orders?<span class="a">Claim it. Pick it up.</span></h1>
    <div class="sub" data-qa="text">Riders claim each order and mark it picked up,<br>right in the MuffinPOS staff app.</div>
    <div class="visual" style="gap:26px;align-items:center">
      <div class="zoom" data-qa="mock" style="width:470px"><img class="qa-img" src="file://{A}crop_detail_claim_ring.png"></div>
      <div style="display:flex;flex-direction:column;gap:18px">{k}</div>
    </div>''' + footer()
    return page("feed", bg("#DCCBFF", "#FFE2CF", "#F5F0FF", "#FFFBF8"), PURPLE, inner)


if __name__ == "__main__":
    name = "48_delivery_sunday_claim_order"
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
