"""Dec 15 10:00 Edmonton: Restaurants & cafés – realistic scene. REAL desktop POS screen (Table 12 order, Send to kitchen)
warped onto the front screen of a real dual-screen counter terminal (Pexels 12935066, stand logo retouched out),
a printed Muffin Bistro receipt matching the order on screen."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1215/")
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from composite import place_screen, patch_out
from realistic import RECEIPT
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ["MP_OUT"]; os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"

photo = Image.open(PH + "muffinpos-cashier-touchscreen.jpg").convert("RGB")
photo = patch_out(photo, (488, 808, 572, 846), (488, 768, 572, 806))   # stand logo
CX, CY, K = 160, 85, 1.5
photo = photo.crop((CX, CY, CX + 720, CY + 900)).resize((1080, 1350), Image.LANCZOS)
Q0 = [(382, 381), (824, 380), (768, 713), (320, 687)]
QUAD = [((x - CX) * K, (y - CY) * K) for x, y in Q0]
scene = place_screen(photo, Image.open(A + "Screenshot_desktop_POS.png"), QUAD,
                     darken=0.93, warm=(1.04, 1.0, 0.95), glare=0.06, soften=0.5)
scene.save(A + "scene_counter_terminal.jpg", quality=94)

FEAT = [("Dine-in & takeaway", "M4 3v8a3 3 0 0 0 6 0V3M7 3v18M17 3c-2 2-2 6 0 8v10"),
        ("Send to kitchen", "M3 5h18v11H3zM8 20h8M12 16v4"),
        ("Thermal receipts", "M7 3h10v18l-2.5-1.5L12 21l-2.5-1.5L7 21zM9.5 8h5M9.5 12h5"),
        ("Works offline", "M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0")]


def post_html():
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:12px;flex:1;justify-content:center">
      <svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="{GREEN_L}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
      <div data-qa="text" style="color:#fff;font-weight:600;font-size:23px;line-height:1.1">{t.replace(' ', '<br>', 1)}</div></div>''' for t, p in FEAT)
    css = BASE_CSS + f"""
    .scene {{ position:absolute; inset:0; background:url(file://{A}scene_counter_terminal.jpg) 0 0/100% 100%; }}
    .fade {{ position:absolute; inset:0; background:linear-gradient(180deg, #08142C 0%, #08142C 20%, rgba(8,20,44,.75) 27%, rgba(8,20,44,0) 33%, rgba(8,20,44,0) 72%, rgba(8,20,44,.88) 82%, #08142C 90%); }}
    .receipt {{ position:absolute; left:84px; top:672px; width:205px; transform:rotate(-6deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.6)); }}
    .receipt img {{ width:100%; height:auto; display:block; }}
    .receipt::after {{ content:''; position:absolute; inset:0; background:linear-gradient(100deg, rgba(0,0,0,.10), rgba(255,255,255,0) 30%, rgba(0,0,0,.06) 70%, rgba(255,255,255,.05)); }}
    """
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>
    <body style="--H:1350px;background:#08142C"><div class="scene"></div><div class="fade"></div>
    <div style="position:absolute;left:64px;top:64px;right:64px;display:flex;justify-content:space-between;align-items:center">
      <div class="logo" data-qa="mock"><img class="qa-img" src="file://{A}MuffinPOS_logo_full.png"></div>
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:26px;text-align:right;line-height:1.25">Restaurants<br><span style="color:{LIME}">&amp; cafés</span></div>
    </div>
    <div style="position:absolute;left:64px;right:64px;top:196px">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:72px;line-height:1.12;padding-bottom:14px">Holiday party table?<br><span style="color:{GREEN_L}">Fire it to the kitchen.</span></div>
    </div>
    <div class="receipt" data-qa="mock"><img src="file://{A}receipt_muffin_bistro.png"></div>
    <div style="position:absolute;left:48px;right:48px;top:1066px;height:96px;display:flex;align-items:center">{feats}</div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''


if __name__ == "__main__":
    name = "23_restaurants_party_fire_kitchen"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 420, "height": 1000}, device_scale_factor=2)
        rh = OUT + "receipt.html"; open(rh, "w").write(RECEIPT)
        pg.goto("file://" + rh); pg.wait_for_timeout(300)
        pg.locator(".r").screenshot(path=A + "receipt_muffin_bistro.png", omit_background=True)
        pg.close()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        h = OUT + name + ".html"; open(h, "w").write(post_html())
        pg.goto("file://" + h); pg.wait_for_timeout(500)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=93); os.remove(png)
        b.close()
    print(json.dumps(errs))
