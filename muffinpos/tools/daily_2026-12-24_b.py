"""Dec 24 17:00 Edmonton: Restaurants & cafés – realistic scene, Christmas Eve dinner on the kitchen display.
REAL MuffinPOS Kitchen display screen (full screenshot) warped onto the front screen of the dual-screen counter terminal
(muffinpos-cashier-touchscreen.jpg, stand logo retouched), with a printed Muffin Bistro receipt matching ticket
#7B4D-000014 / KT-1182 Grill on that screen (2x Classic Burger, 1x French Fries, seat 1; real POS menu prices, 5% GST)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1224/")
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from composite import place_screen, patch_out
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ["MP_OUT"]; os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

photo = Image.open(PH + "muffinpos-cashier-touchscreen.jpg").convert("RGB")
photo = patch_out(photo, (488, 808, 572, 846), (488, 768, 572, 806))   # stand logo
CX, CY, K = 160, 85, 1.5
photo = photo.crop((CX, CY, CX + 720, CY + 900)).resize((1080, 1350), Image.LANCZOS)
Q0 = [(382, 381), (824, 380), (768, 713), (320, 687)]
QUAD = [((x - CX) * K, (y - CY) * K) for x, y in Q0]
kds = Image.open(A + "Screenshot_kitchen_display.png").convert("RGB").resize((1280, 888), Image.LANCZOS)
scene = place_screen(photo, kds, QUAD, darken=0.92, warm=(1.04, 1.0, 0.95), glare=0.06, soften=0.5)
scene.save(A + "scene_terminal_kds.jpg", quality=94)

RECEIPT = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url(file://{MONO})}} @font-face{{font-family:M;src:url(file://{MONO_B});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:420px;background:transparent}}
.r{{width:420px;background:#FBFAF6;padding:30px 28px 46px;font-family:M;color:#222;font-size:20px;line-height:1.5;
  clip-path:polygon(0 0,100% 0,100% 96%,95% 100%,90% 96%,85% 100%,80% 96%,75% 100%,70% 96%,65% 100%,60% 96%,55% 100%,50% 96%,45% 100%,40% 96%,35% 100%,30% 96%,25% 100%,20% 96%,15% 100%,10% 96%,5% 100%,0 96%)}}
.c{{text-align:center}} .b{{font-weight:700}} .row{{display:flex;justify-content:space-between}} hr{{border:0;border-top:2px dashed #999;margin:10px 0}}
.big{{font-size:27px}}
</style></head><body><div class="r">
<div class="c"><img src="file://{A}MuffinPOS_logo_mark.png" style="width:60px;height:auto;filter:grayscale(1) contrast(1.4)"></div>
<div class="c b big" style="margin-top:6px">MUFFIN BISTRO</div>
<div class="c">Downtown</div>
<hr>
<div class="row"><span>Order #7B4D-000014</span></div>
<div class="row"><span>Ticket KT-1182 · Grill</span></div>
<hr>
<div class="row"><span>2x Classic Burger</span><span>25.98</span></div>
<div class="row"><span>1x French Fries</span><span>4.99</span></div>
<div class="row"><span>&nbsp; Seat 1</span></div>
<hr>
<div class="row"><span>Subtotal</span><span>30.97</span></div>
<div class="row"><span>GST 5%</span><span>1.55</span></div>
<div class="row b big" style="margin-top:6px"><span>TOTAL CAD</span><span>32.52</span></div>
<div class="row"><span>Card</span><span>32.52</span></div>
<hr>
<div class="c b">Thank you!</div>
</div></body></html>"""

FEAT = [("Kitchen display", "M3 5h18v11H3zM8 20h8M12 16v4"),
        ("Seat numbers", "M5 11V6a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v5M4 11h16v4H4zM6 15v5M18 15v5"),
        ("Ticket timers", "M12 7v5l3 2M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z"),
        ("Works offline", "M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0")]


def post_html():
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:12px;flex:1;justify-content:center">
      <svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="{GREEN_L}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
      <div data-qa="text" style="color:#fff;font-weight:600;font-size:23px;line-height:1.1">{t.replace(' ', '<br>', 1)}</div></div>''' for t, p in FEAT)
    css = BASE_CSS + f"""
    .scene {{ position:absolute; inset:0; background:url(file://{A}scene_terminal_kds.jpg) 0 0/100% 100%; }}
    .fade {{ position:absolute; inset:0; background:linear-gradient(180deg, #08142C 0%, #08142C 20%, rgba(8,20,44,.75) 27%, rgba(8,20,44,0) 33%, rgba(8,20,44,0) 72%, rgba(8,20,44,.88) 82%, #08142C 90%); }}
    .receipt {{ position:absolute; left:786px; top:688px; width:204px; transform:rotate(5deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.6)); }}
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
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:72px;line-height:1.12;padding-bottom:14px">Christmas Eve dinner?<br><span style="color:{GREEN_L}">Every ticket, every seat.</span></div>
    </div>
    <div class="receipt" data-qa="mock"><img src="file://{A}receipt_xmas_kds.png"></div>
    <div style="position:absolute;left:48px;right:48px;top:1066px;height:96px;display:flex;align-items:center">{feats}</div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''


if __name__ == "__main__":
    name = "42_restaurants_christmas_eve_kds_terminal"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 420, "height": 900}, device_scale_factor=2)
        rh = OUT + "receipt_b.html"; open(rh, "w").write(RECEIPT)
        pg.goto("file://" + rh); pg.wait_for_timeout(300)
        pg.locator(".r").screenshot(path=A + "receipt_xmas_kds.png", omit_background=True)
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
