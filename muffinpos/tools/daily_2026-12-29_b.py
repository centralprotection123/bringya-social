"""Dec 29 17:00 Edmonton: Delivery / online orders - realistic scene, busy night downtown (holiday week; world junior
hockey in Edmonton, not named). REAL companion-app order detail (downtown Edmonton map with Drop pin, Delivery / Ready
for rider / COD unpaid, CAD 10.16, demo customer card, Claim this order) warped onto a real iPad on a stand on a dark
wooden table (muffinpos-tablet-blank-rustic-table.jpg), with a printed delivery slip matching the screen."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1229b/")
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from composite import place_screen
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ["MP_OUT"]; os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

QUAD = [(668, 181), (1165, 181), (1172, 845), (656, 845)]
S = 0.80
photo = Image.open(PH + "muffinpos-tablet-blank-rustic-table.jpg").convert("RGB")
shot = Image.open(A + "Screenshot_app_detail.png").convert("RGB")
sw = shot.width; sh = round(sw * (QUAD[2][1] - QUAD[0][1]) / (QUAD[1][0] - QUAD[0][0]))
Y0 = int(os.environ.get("Y0", "130"))
shot = shot.crop((0, Y0, sw, Y0 + sh))
shot.save(A + "crop_app_detail_tablet.png")
scene = place_screen(photo, shot, QUAD, darken=0.95, warm=(1.02, 1.0, 0.98), glare=0.05, soften=0.5)
scene.save(A + "scene_tablet_rustic_detail.jpg", quality=94)
SL, ST = round(410 - 912 * S), round(418 - 181 * S)

RECEIPT = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url(file://{MONO})}} @font-face{{font-family:M;src:url(file://{MONO_B});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:420px;background:transparent}}
.r{{width:420px;background:#FBFAF6;padding:30px 28px 46px;font-family:M;color:#222;font-size:20px;line-height:1.5;
  clip-path:polygon(0 0,100% 0,100% 96%,95% 100%,90% 96%,85% 100%,80% 96%,75% 100%,70% 96%,65% 100%,60% 96%,55% 100%,50% 96%,45% 100%,40% 96%,35% 100%,30% 96%,25% 100%,20% 96%,15% 100%,10% 96%,5% 100%,0 96%)}}
.c{{text-align:center}} .b{{font-weight:700}} .row{{display:flex;justify-content:space-between}} hr{{border:0;border-top:2px dashed #999;margin:10px 0}}
.big{{font-size:27px}}
</style></head><body><div class="r">
<div class="c"><img src="file://{A}MuffinPOS_logo_mark.png" style="width:60px;height:auto;filter:grayscale(1) contrast(1.4)"></div>
<div class="c b big" style="margin-top:6px">DELIVERY</div>
<div class="c">Ready for rider</div>
<hr>
<div class="b">#WEB-1795168973723</div>
<div>Sarah Thompson</div>
<div>Edmonton, AB, Canada</div>
<hr>
<div class="row"><span>Type</span><span>Delivery</span></div>
<div class="row"><span>Status</span><span>Ready for rider</span></div>
<div class="row"><span>Payment</span><span>COD unpaid</span></div>
<hr>
<div class="row b big" style="margin-top:6px"><span>TOTAL CAD</span><span>10.16</span></div>
<hr>
<div class="c">muffinpos.com</div>
</div></body></html>"""

FEAT = [("Drop on map", "M12 21s-7-6.5-7-11a7 7 0 0 1 14 0c0 4.5-7 11-7 11zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z"),
        ("Directions & call", "M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"),
        ("Ready for rider", "M5 12l4 4L19 6"),
        ("COD tracking", "M3 7h18v10H3zM12 14.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5zM6 10v4M18 10v4")]


def post_html():
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:12px;flex:1;justify-content:center">
      <svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="{GREEN_L}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
      <div data-qa="text" style="color:#fff;font-weight:600;font-size:23px;line-height:1.1">{t.replace(' ', '<br>', 1)}</div></div>''' for t, p in FEAT)
    css = BASE_CSS + f"""
    .scene {{ position:absolute; left:{SL}px; top:{ST}px; width:{round(1800*S)}px; height:{round(1200*S)}px;
      background:url(file://{A}scene_tablet_rustic_detail.jpg) 0 0/100% 100%; -webkit-mask-image:linear-gradient(#000 88%, transparent); }}
    .fade {{ position:absolute; inset:0; background:linear-gradient(180deg, #08142C 0%, #08142C 22%, rgba(8,20,44,.78) 29%, rgba(8,20,44,0) 36%, rgba(8,20,44,0) 72%, rgba(8,20,44,.88) 84%, #08142C 92%); }}
    .receipt {{ position:absolute; left:742px; top:590px; width:236px; transform:rotate(1.2deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.6)); }}
    .receipt img {{ width:100%; height:auto; display:block; }}
    .receipt::after {{ content:''; position:absolute; inset:0; background:linear-gradient(100deg, rgba(0,0,0,.10), rgba(255,255,255,0) 30%, rgba(0,0,0,.06) 70%, rgba(255,255,255,.05)); }}
    """
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>
    <body style="--H:1350px;background:#08142C"><div class="scene"></div><div class="fade"></div>
    <div style="position:absolute;left:64px;top:64px;right:64px;display:flex;justify-content:space-between;align-items:center">
      <div class="logo" data-qa="mock"><img class="qa-img" src="file://{A}MuffinPOS_logo_full.png"></div>
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:26px;text-align:right;line-height:1.25">Delivery &amp;<br><span style="color:{LIME}">online orders</span></div>
    </div>
    <div style="position:absolute;left:64px;right:64px;top:196px">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:72px;line-height:1.12;padding-bottom:14px">Busy night downtown?<br><span style="color:{GREEN_L}">Every drop, on the map.</span></div>
    </div>
    <div class="receipt" data-qa="mock"><img src="file://{A}receipt_delivery_slip.png"></div>
    <div style="position:absolute;left:48px;right:48px;top:1066px;height:96px;display:flex;align-items:center">{feats}</div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''


if __name__ == "__main__":
    name = "52_delivery_downtown_night_map_tablet"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 420, "height": 900}, device_scale_factor=2)
        rh = OUT + "receipt.html"; open(rh, "w").write(RECEIPT)
        pg.goto("file://" + rh); pg.wait_for_timeout(300)
        pg.locator(".r").screenshot(path=A + "receipt_delivery_slip.png", omit_background=True)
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
