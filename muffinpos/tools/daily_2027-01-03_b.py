"""Jan 3 17:00 Edmonton: Restaurants & cafés - realistic scene, Sunday dinner, kitchen display Start preparing /
Mark ready / Bump. REAL MuffinPOS kitchen display screen (cropped to the terminal's screen ratio) warped onto the
counter terminal in muffinpos-empty-restaurant-counter.jpg (Pexels 12935047, red third-party logos inpainted),
with a printed kitchen ticket matching ticket KT-1175 on that screen (Order #7B4D-000009, Grill, 7 items:
3x Classic Burger, 1x Tomato Soup (seat 1), 1x French Fries, 2x Cola)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d0103/")
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from composite import place_screen
from playwright.sync_api import sync_playwright
from PIL import Image
import cv2, numpy as np

OUT = os.environ["MP_OUT"]; os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

photo = Image.open(PH + "muffinpos-empty-restaurant-counter.jpg").convert("RGB")
arr = np.array(photo); mask = np.zeros(arr.shape[:2], np.uint8)
for x0, y0, x1, y1 in [(562, 1092, 630, 1121), (908, 1010, 948, 1031)]:
    r = arr[y0:y1, x0:x1].astype(int)
    mask[y0:y1, x0:x1] = ((r[..., 0] - r[..., 2]) > 8) * 255
mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
photo = Image.fromarray(cv2.inpaint(arr, mask, 5, cv2.INPAINT_TELEA))
# different framing from Dec 22: tighter on the screen
CX, CY, CW = 150, 380, 800
photo = photo.crop((CX, CY, CX + CW, CY + CW))
K = 1080 / CW
photo = photo.resize((1080, 1080), Image.LANCZOS)
Q0 = [(303.5, 605), (687.5, 610), (693.5, 842), (301.5, 843)]
QUAD = [((x - CX) * K, (y - CY) * K) for x, y in Q0]
kds = Image.open(A + "Screenshot_kitchen_display.png").convert("RGB")
ratio = (687.5 - 303.5) / (843 - 605)          # ~1.61
kh = int(640 / ratio)
kds = kds.crop((0, 4, 640, 4 + kh))
scene = place_screen(photo, kds.resize((640 * 2, kh * 2), Image.LANCZOS), QUAD,
                     darken=0.93, warm=(1.04, 1.0, 0.95), glare=0.06, soften=0.5)
scene.save(A + "scene_counter_kds.jpg", quality=94)

TICKET = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url(file://{MONO})}} @font-face{{font-family:M;src:url(file://{MONO_B});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:420px;background:transparent}}
.r{{width:420px;background:#FBFAF6;padding:30px 28px 46px;font-family:M;color:#222;font-size:22px;line-height:1.5;
  clip-path:polygon(0 0,100% 0,100% 95%,95% 100%,90% 95%,85% 100%,80% 95%,75% 100%,70% 95%,65% 100%,60% 95%,55% 100%,50% 95%,45% 100%,40% 95%,35% 100%,30% 95%,25% 100%,20% 95%,15% 100%,10% 95%,5% 100%,0 95%)}}
.c{{text-align:center}} .b{{font-weight:700}} .row{{display:flex;justify-content:space-between}} hr{{border:0;border-top:2px dashed #999;margin:10px 0}}
.big{{font-size:30px}}
</style></head><body><div class="r">
<div class="c"><img src="file://{A}MuffinPOS_logo_mark.png" style="width:60px;height:auto;filter:grayscale(1) contrast(1.4)"></div>
<div class="c b big" style="margin-top:6px">KITCHEN TICKET</div>
<div class="c">Muffin Bistro · Grill</div>
<hr>
<div class="row b"><span>KT-1175</span><span>7 items</span></div>
<div class="row"><span>Order #7B4D-000009</span></div>
<hr>
<div class="row b"><span>3x Classic Burger</span></div>
<div class="row b"><span>1x Tomato Soup</span></div>
<div class="row"><span>   (seat 1)</span></div>
<div class="row b"><span>1x French Fries</span></div>
<div class="row b"><span>2x Cola</span></div>
<hr>
<div class="c b">-- GRILL --</div>
</div></body></html>"""

FEAT = [("Kitchen display", "M3 5h18v11H3zM8 20h8M12 16v4"),
        ("Minutes on tickets", "M12 7v5l3 2M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0z"),
        ("Seat numbers", "M6 20v-6h12v6M6 14V6a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v8"),
        ("Works offline", "M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0")]


def post_html():
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:12px;flex:1;justify-content:center">
      <svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="{GREEN_L}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
      <div data-qa="text" style="color:#fff;font-weight:600;font-size:23px;line-height:1.1">{t.replace(' ', '<br>', 1)}</div></div>''' for t, p in FEAT)
    css = BASE_CSS + f"""
    .scene {{ position:absolute; left:0; top:250px; width:1080px; height:1080px; background:url(file://{A}scene_counter_kds.jpg) center/cover; }}
    .fade {{ position:absolute; inset:0; background:linear-gradient(180deg, #08142C 0%, #08142C 21%, rgba(8,20,44,.72) 27%, rgba(8,20,44,0) 34%, rgba(8,20,44,0) 70%, rgba(8,20,44,.86) 82%, #08142C 92%); }}
    .receipt {{ position:absolute; left:770px; top:640px; width:220px; transform:rotate(5deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.6)); }}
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
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:72px;line-height:1.12;padding-bottom:14px">Sunday dinner rush?<br><span style="color:{GREEN_L}">Start. Ready. Bump.</span></div>
    </div>
    <div class="receipt" data-qa="mock"><img src="file://{A}ticket_kt1175.png"></div>
    <div style="position:absolute;left:48px;right:48px;top:1066px;height:96px;display:flex;align-items:center">{feats}</div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''


if __name__ == "__main__":
    name = "62_restaurants_sunday_dinner_kds_bump_counter"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 420, "height": 1000}, device_scale_factor=2)
        rh = OUT + "ticket.html"; open(rh, "w").write(TICKET)
        pg.goto("file://" + rh); pg.wait_for_timeout(300)
        pg.locator(".r").screenshot(path=A + "ticket_kt1175.png", omit_background=True)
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
