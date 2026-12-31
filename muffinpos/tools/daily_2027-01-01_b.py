"""Jan 1 17:00 Edmonton: Restaurants & cafés - realistic scene, New Year's Day dinner, item notes on the order.
REAL MuffinPOS desktop POS screen warped onto the café counter terminal (muffinpos-cafe-register-computer.jpg,
third-party labels retouched), with a printed Muffin Bistro guest check matching order #7B4D-000003 on that screen
(Table 12, 2x Classic Burger 'Note: No onions', Catch of the Day, French Fries 10% off line, 2x Cola; Items 63.94,
line discounts -0.50, tax 3.17, total CAD 66.61; card 66.61 / cash 66.60 rounded)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d0101/")
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from composite import place_screen, patch_out
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ["MP_OUT"]; os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

photo = Image.open(PH + "muffinpos-cafe-register-computer.jpg").convert("RGB")
photo = patch_out(photo, (842, 862, 876, 912), (900, 862, 934, 912))     # speaker side text
photo = patch_out(photo, (805, 885, 842, 912), (775, 885, 812, 912))     # orange gadget label
photo = patch_out(photo, (942, 949, 986, 975), (942, 985, 986, 1011))    # front printer label
photo = patch_out(photo, (1084, 932, 1138, 958), (1084, 905, 1138, 931)) # rear printer label
pos = Image.open(A + "Screenshot_desktop_POS.png").convert("RGB")
scene = place_screen(photo, pos, [(785, 385), (1130, 385), (997, 682), (652, 664)],
                     darken=0.88, warm=(1.04, 1.0, 0.94), glare=0.08, soften=0.5)
CX, CY, CW = 470, 250, 880
scene = scene.crop((CX, CY, CX + CW, CY + CW)).resize((1080, 1080), Image.LANCZOS)
scene.save(A + "scene_cafe_pos_notes.jpg", quality=94)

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
<div class="c b">GUEST CHECK</div>
<div class="row"><span>Order #7B4D-000003</span></div>
<div class="row"><span>Dine in · Table 12</span></div>
<hr>
<div class="row"><span>2x Classic Burger</span><span>25.98</span></div>
<div class="row b"><span>  * Note: No onions</span></div>
<div class="row"><span>1x Catch of the Day</span><span>26.99</span></div>
<div class="row"><span>1x French Fries</span><span>4.99</span></div>
<div class="row"><span>  10% off line</span><span>-0.50</span></div>
<div class="row"><span>2x Cola</span><span>5.98</span></div>
<hr>
<div class="row"><span>Items</span><span>63.94</span></div>
<div class="row"><span>Line discounts</span><span>-0.50</span></div>
<div class="row"><span>Tax</span><span>3.17</span></div>
<div class="row b big" style="margin-top:6px"><span>TOTAL CAD</span><span>66.61</span></div>
<div class="row"><span>Card</span><span>66.61</span></div>
<div class="row"><span>Cash (rounded)</span><span>66.60</span></div>
<hr>
<div class="c b">Thank you!</div>
</div></body></html>"""

FEAT = [("Item notes", "M5 3h10l4 4v14H5zM8 11h8M8 15h6"),
        ("Send to kitchen", "M3 5h18v11H3zM8 20h8M12 16v4"),
        ("Thermal receipts", "M7 3h10v18l-2.5-1.5L12 21l-2.5-1.5L7 21zM9.5 8h5M9.5 12h5"),
        ("Works offline", "M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0")]


def post_html():
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:12px;flex:1;justify-content:center">
      <svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="{GREEN_L}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
      <div data-qa="text" style="color:#fff;font-weight:600;font-size:23px;line-height:1.1">{t.replace(' ', '<br>', 1)}</div></div>''' for t, p in FEAT)
    css = BASE_CSS + f"""
    .scene {{ position:absolute; left:0; top:250px; width:1080px; height:1080px; background:url(file://{A}scene_cafe_pos_notes.jpg) center/cover; }}
    .fade {{ position:absolute; inset:0; background:linear-gradient(180deg, #08142C 0%, #08142C 21%, rgba(8,20,44,.72) 28%, rgba(8,20,44,0) 36%, rgba(8,20,44,0) 70%, rgba(8,20,44,.86) 82%, #08142C 92%); }}
    .receipt {{ position:absolute; left:742px; top:606px; width:228px; transform:rotate(5deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.6)); }}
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
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:72px;line-height:1.12;padding-bottom:14px">New Year&#39;s Day dinner?<br><span style="color:{GREEN_L}">No onions? Noted.</span></div>
    </div>
    <div class="receipt" data-qa="mock"><img src="file://{A}receipt_guest_check_notes.png"></div>
    <div style="position:absolute;left:48px;right:48px;top:1066px;height:96px;display:flex;align-items:center">{feats}</div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''


if __name__ == "__main__":
    name = "58_restaurants_new_years_day_item_notes_cafe"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 420, "height": 900}, device_scale_factor=2)
        rh = OUT + "receipt_b.html"; open(rh, "w").write(RECEIPT)
        pg.goto("file://" + rh); pg.wait_for_timeout(300)
        pg.locator(".r").screenshot(path=A + "receipt_guest_check_notes.png", omit_background=True)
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
