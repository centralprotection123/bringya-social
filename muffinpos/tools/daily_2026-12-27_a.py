"""Dec 27 10:00 Edmonton: Owners (all business types) – realistic scene, 'Boxing Week Sunday, your week in one tap'. REAL
companion-app Reports screen (7 days chip, 7-day total, sales by day, top items) warped onto a real iPad on a bamboo stand
(Pexels 6373027), with a printed 7-day summary slip matching the screen."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1227/")
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from composite import place_screen
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ["MP_OUT"]; os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

QUAD = [(765, 947), (1353, 1051), (1164, 1963), (589, 1793)]
S = 0.70
photo = Image.open(PH + "muffinpos-tablet-blank-bamboo-stand.jpg").convert("RGB")
shot = Image.open(A + "Screenshot_app_reports.png").convert("RGB")
sw = shot.width; sh = round(sw * 4 / 3)
Y0 = int(os.environ.get("Y0", "170"))
shot = shot.crop((0, Y0, sw, Y0 + sh))
shot.save(A + "crop_app_reports_tablet.png")
scene = place_screen(photo, shot, QUAD, darken=0.95, warm=(1.02, 1.0, 0.98), glare=0.05, soften=0.5)
scene.save(A + "scene_tablet_bamboo_reports.jpg", quality=94)
SL, ST = -10, round(380 - 947 * S)

RECEIPT = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url(file://{MONO})}} @font-face{{font-family:M;src:url(file://{MONO_B});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:420px;background:transparent}}
.r{{width:420px;background:#FBFAF6;padding:30px 28px 46px;font-family:M;color:#222;font-size:20px;line-height:1.5;
  clip-path:polygon(0 0,100% 0,100% 96%,95% 100%,90% 96%,85% 100%,80% 96%,75% 100%,70% 96%,65% 100%,60% 96%,55% 100%,50% 96%,45% 100%,40% 96%,35% 100%,30% 96%,25% 100%,20% 96%,15% 100%,10% 96%,5% 100%,0 96%)}}
.c{{text-align:center}} .b{{font-weight:700}} .row{{display:flex;justify-content:space-between}} hr{{border:0;border-top:2px dashed #999;margin:10px 0}}
.big{{font-size:27px}}
</style></head><body><div class="r">
<div class="c"><img src="file://{A}MuffinPOS_logo_mark.png" style="width:60px;height:auto;filter:grayscale(1) contrast(1.4)"></div>
<div class="c b big" style="margin-top:6px">LAST 7 DAYS</div>
<div class="c">Owner summary</div>
<hr>
<div class="row"><span>Paid sales</span><span>5</span></div>
<div class="row"><span>Tax</span><span>2.60</span></div>
<div class="row"><span>Discount</span><span>0.00</span></div>
<hr>
<div class="b">TOP ITEMS</div>
<div class="row"><span>2 Classic Burger</span><span>25.98</span></div>
<div class="row"><span>1 Choc. Mousse</span><span>12.42</span></div>
<div class="row"><span>1 Soup of Day</span><span>10.16</span></div>
<hr>
<div class="row b big" style="margin-top:6px"><span>7 DAYS CAD</span><span>55.54</span></div>
<hr>
<div class="c">muffinpos.com</div>
</div></body></html>"""

FEAT = [("7-day total", "M4 19V10M10 19V5M16 19v-7M22 19H2"),
        ("Paid sales", "M4 6h16v12H4zM4 10h16M8 15h3"),
        ("Tax & discounts", "M7 17L17 7M8 8h0M16 16h0M5 12a7 7 0 1 0 14 0a7 7 0 1 0-14 0"),
        ("Top items", "M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z")]


def post_html():
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:12px;flex:1;justify-content:center">
      <svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="{GREEN_L}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
      <div data-qa="text" style="color:#fff;font-weight:600;font-size:23px;line-height:1.1">{t.replace(' ', '<br>', 1)}</div></div>''' for t, p in FEAT)
    css = BASE_CSS + f"""
    .scene {{ position:absolute; left:{SL}px; top:{ST}px; width:{round(1800*S)}px; height:{round(2700*S)}px;
      background:url(file://{A}scene_tablet_bamboo_reports.jpg) 0 0/100% 100%; -webkit-mask-image:linear-gradient(#000 88%, transparent); }}
    .fade {{ position:absolute; inset:0; background:linear-gradient(180deg, #08142C 0%, #08142C 22%, rgba(8,20,44,.78) 29%, rgba(8,20,44,0) 36%, rgba(8,20,44,0) 70%, rgba(8,20,44,.9) 81%, #08142C 88%); }}
    .receipt {{ position:absolute; left:96px; top:600px; width:246px; transform:rotate(-3deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.6)); }}
    .receipt img {{ width:100%; height:auto; display:block; }}
    .receipt::after {{ content:''; position:absolute; inset:0; background:linear-gradient(100deg, rgba(0,0,0,.10), rgba(255,255,255,0) 30%, rgba(0,0,0,.06) 70%, rgba(255,255,255,.05)); }}
    """
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>
    <body style="--H:1350px;background:#08142C"><div class="scene"></div><div class="fade"></div>
    <div style="position:absolute;left:64px;top:64px;right:64px;display:flex;justify-content:space-between;align-items:center">
      <div class="logo" data-qa="mock"><img class="qa-img" src="file://{A}MuffinPOS_logo_full.png"></div>
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:26px;text-align:right;line-height:1.25">Owner app<br><span style="color:{LIME}">all business types</span></div>
    </div>
    <div style="position:absolute;left:64px;right:64px;top:196px">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:66px;line-height:1.13;padding-bottom:14px">Boxing Week Sunday?<br><span style="color:{GREEN_L}">Your week, in one tap.</span></div>
    </div>
    <div class="receipt" data-qa="mock"><img src="file://{A}receipt_7days.png"></div>
    <div style="position:absolute;left:48px;right:48px;top:1066px;height:96px;display:flex;align-items:center">{feats}</div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''


if __name__ == "__main__":
    name = "47_owners_boxing_week_7days_tablet"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 420, "height": 900}, device_scale_factor=2)
        rh = OUT + "receipt.html"; open(rh, "w").write(RECEIPT)
        pg.goto("file://" + rh); pg.wait_for_timeout(300)
        pg.locator(".r").screenshot(path=A + "receipt_7days.png", omit_background=True)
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
