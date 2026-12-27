"""Dec 28 17:00 Edmonton: Restaurants & cafes - realistic scene, holiday week dinner crowds. REAL companion-app waiter
Tables screen (Walk-in / Takeout, Table 1 seats 8, Window 1-2, Booth A, AVAILABLE, Seat guests; 3:4 crop y150) warped onto a
real iPad on a wooden stand (muffinpos-tablet-blank-stand-plant.jpg), with a printed floor slip matching the screen."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1228b/")
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from composite import place_screen
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ["MP_OUT"]; os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

QUAD = [(770, 1273), (1445, 1375), (1270, 2363), (604, 2200)]
S = 0.66
photo = Image.open(PH + "muffinpos-tablet-blank-stand-plant.jpg").convert("RGB")
shot = Image.open(A + "Screenshot_app_tables.png").convert("RGB")
sw = shot.width; sh = round(sw * 4 / 3)
Y0 = int(os.environ.get("Y0", "150"))
shot = shot.crop((0, Y0, sw, Y0 + sh))
shot.save(A + "crop_app_tables_tablet.png")
scene = place_screen(photo, shot, QUAD, darken=0.95, warm=(1.02, 1.0, 0.98), glare=0.05, soften=0.5)
scene.save(A + "scene_tablet_plant_tables.jpg", quality=94)
SL, ST = -20, round(380 - 1273 * S)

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
<div class="c">Tables</div>
<hr>
<div class="row b"><span>Table</span><span>Seats</span></div>
<div class="row"><span>Table 1</span><span>8</span></div>
<div class="row"><span>Window 1</span><span>4</span></div>
<div class="row"><span>Window 2</span><span>4</span></div>
<div class="row"><span>Booth A</span><span>4</span></div>
<div class="row"><span>Patio</span><span>4</span></div>
<div class="row"><span>Bar 1</span><span>4</span></div>
<hr>
<div class="c b">ALL AVAILABLE</div>
<div class="c">Walk-in / Takeout: no table</div>
</div></body></html>"""

FEAT = [("Table status", "M4 10h16M7 10v9M17 10v9M12 5v5M4 10l2-5h12l2 5"),
        ("Seat guests", "M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0"),
        ("Walk-in & takeout", "M6 7h12l-1 13H7zM9 7a3 3 0 0 1 6 0"),
        ("Fire to kitchen", "M12 3c1 4 5 5 5 10a5 5 0 0 1-10 0c0-3 2-4 2-7 2 1 3 3 3 5")]


def post_html():
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:12px;flex:1;justify-content:center">
      <svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="{GREEN_L}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
      <div data-qa="text" style="color:#fff;font-weight:600;font-size:23px;line-height:1.1">{t.replace(' ', '<br>', 1)}</div></div>''' for t, p in FEAT)
    css = BASE_CSS + f"""
    .scene {{ position:absolute; left:{SL}px; top:{ST}px; width:{round(1800*S)}px; height:{round(2700*S)}px;
      background:url(file://{A}scene_tablet_plant_tables.jpg) 0 0/100% 100%; -webkit-mask-image:linear-gradient(#000 88%, transparent); }}
    .fade {{ position:absolute; inset:0; background:linear-gradient(180deg, #08142C 0%, #08142C 22%, rgba(8,20,44,.78) 29%, rgba(8,20,44,0) 36%, rgba(8,20,44,0) 70%, rgba(8,20,44,.9) 81%, #08142C 88%); }}
    .receipt {{ position:absolute; left:96px; top:600px; width:246px; transform:rotate(-4deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.6)); }}
    .receipt img {{ width:100%; height:auto; display:block; }}
    .receipt::after {{ content:''; position:absolute; inset:0; background:linear-gradient(100deg, rgba(0,0,0,.10), rgba(255,255,255,0) 30%, rgba(0,0,0,.06) 70%, rgba(255,255,255,.05)); }}
    """
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>
    <body style="--H:1350px;background:#08142C"><div class="scene"></div><div class="fade"></div>
    <div style="position:absolute;left:64px;top:64px;right:64px;display:flex;justify-content:space-between;align-items:center">
      <div class="logo" data-qa="mock"><img class="qa-img" src="file://{A}MuffinPOS_logo_full.png"></div>
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:26px;text-align:right;line-height:1.25">Restaurants<br><span style="color:{LIME}">&amp; caf&eacute;s</span></div>
    </div>
    <div style="position:absolute;left:64px;right:64px;top:196px">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:72px;line-height:1.12;padding-bottom:14px">Holiday week crowds?<br><span style="color:{GREEN_L}">Every table, one screen.</span></div>
    </div>
    <div class="receipt" data-qa="mock"><img src="file://{A}receipt_tables_slip.png"></div>
    <div style="position:absolute;left:48px;right:48px;top:1066px;height:96px;display:flex;align-items:center">{feats}</div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''


if __name__ == "__main__":
    name = "50_restaurants_holiday_week_tables_tablet"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 420, "height": 900}, device_scale_factor=2)
        rh = OUT + "receipt.html"; open(rh, "w").write(RECEIPT)
        pg.goto("file://" + rh); pg.wait_for_timeout(300)
        pg.locator(".r").screenshot(path=A + "receipt_tables_slip.png", omit_background=True)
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
