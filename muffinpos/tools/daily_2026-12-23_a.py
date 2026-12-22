"""Dec 23 10:00 Edmonton: Owners (all business types) – realistic scene, 'home for the holidays'. REAL companion-app Owner
overview screen (crop) warped onto a real iPad on a stand at a wooden counter (Pexels 6372973), a printed 'Today' summary slip
matching the screen."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1223/")
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from composite import place_screen
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ["MP_OUT"]; os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

QUAD = [(466, 278), (926, 282), (929, 882), (466, 883)]
S = 0.85
photo = Image.open(PH + "muffinpos-tablet-blank-stand-ornate.jpg").convert("RGB")
shot = Image.open(A + "Screenshot_app_overview.png").convert("RGB")
sw = shot.width; sh = round(sw * (QUAD[2][1] - QUAD[0][1]) / (QUAD[1][0] - QUAD[0][0]))
Y0 = int(os.environ.get("Y0", "170"))
shot = shot.crop((0, Y0, sw, Y0 + sh))
shot.save(A + "crop_app_overview_ornate.png")
scene = place_screen(photo, shot, QUAD, darken=0.93, warm=(1.03, 1.0, 0.96), glare=0.06, soften=0.5)
scene.save(A + "scene_tablet_ornate_owner.jpg", quality=94)
SL, ST = round(540 - 697 * S), round(440 - 279 * S)

RECEIPT = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url(file://{MONO})}} @font-face{{font-family:M;src:url(file://{MONO_B});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:420px;background:transparent}}
.r{{width:420px;background:#FBFAF6;padding:30px 28px 46px;font-family:M;color:#222;font-size:20px;line-height:1.5;
  clip-path:polygon(0 0,100% 0,100% 96%,95% 100%,90% 96%,85% 100%,80% 96%,75% 100%,70% 96%,65% 100%,60% 96%,55% 100%,50% 96%,45% 100%,40% 96%,35% 100%,30% 96%,25% 100%,20% 96%,15% 100%,10% 96%,5% 100%,0 96%)}}
.c{{text-align:center}} .b{{font-weight:700}} .row{{display:flex;justify-content:space-between}} hr{{border:0;border-top:2px dashed #999;margin:10px 0}}
.big{{font-size:27px}}
</style></head><body><div class="r">
<div class="c"><img src="file://{A}MuffinPOS_logo_mark.png" style="width:60px;height:auto;filter:grayscale(1) contrast(1.4)"></div>
<div class="c b big" style="margin-top:6px">TODAY</div>
<div class="c">Owner summary</div>
<hr>
<div class="row"><span>Sales</span><span>5</span></div>
<div class="row"><span>Average</span><span>11.11</span></div>
<div class="row"><span>vs last week</span><span>+8.75</span></div>
<hr>
<div class="row"><span>Open tills</span><span>1</span></div>
<div class="row"><span>Online waiting</span><span>0</span></div>
<div class="row"><span>Low stock</span><span>0</span></div>
<hr>
<div class="row b big" style="margin-top:6px"><span>TODAY CAD</span><span>55.54</span></div>
<hr>
<div class="c b">muffinpos.com</div>
</div></body></html>"""

FEAT = [("Today's sales", "M4 19V10M10 19V5M16 19v-7M22 19H2"),
        ("vs last week", "M3 17l6-6 4 4 8-8M15 7h6v6"),
        ("Open tills", "M4 9h16v10H4zM7 5h10v4M8 13h2M12 13h2M16 13h0"),
        ("Online orders", "M6 7h12l-1 13H7zM9 7a3 3 0 0 1 6 0")]


def post_html():
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:12px;flex:1;justify-content:center">
      <svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="{GREEN_L}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
      <div data-qa="text" style="color:#fff;font-weight:600;font-size:23px;line-height:1.1">{t.replace(' ', '<br>', 1)}</div></div>''' for t, p in FEAT)
    css = BASE_CSS + f"""
    .scene {{ position:absolute; left:{SL}px; top:{ST}px; width:{round(1800*S)}px; height:{round(1200*S)}px;
      background:url(file://{A}scene_tablet_ornate_owner.jpg) 0 0/100% 100%; -webkit-mask-image:linear-gradient(#000 88%, transparent); }}
    .fade {{ position:absolute; inset:0; background:linear-gradient(180deg, #08142C 0%, #08142C 22%, rgba(8,20,44,.78) 29%, rgba(8,20,44,0) 36%, rgba(8,20,44,0) 72%, rgba(8,20,44,.88) 84%, #08142C 92%); }}
    .receipt {{ position:absolute; left:756px; top:566px; width:226px; transform:rotate(3deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.6)); }}
    .receipt img {{ width:100%; height:auto; display:block; }}
    .receipt::after {{ content:''; position:absolute; inset:0; background:linear-gradient(100deg, rgba(0,0,0,.10), rgba(255,255,255,0) 30%, rgba(0,0,0,.06) 70%, rgba(255,255,255,.05)); }}
    """
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>
    <body style="--H:1350px;background:#08142C"><div class="scene"></div><div class="fade"></div>
    <div style="position:absolute;left:64px;top:64px;right:64px;display:flex;justify-content:space-between;align-items:center">
      <div class="logo" data-qa="mock"><img class="qa-img" src="file://{A}MuffinPOS_logo_full.png"></div>
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:26px;text-align:right;line-height:1.25">Owners<br><span style="color:{LIME}">all business types</span></div>
    </div>
    <div style="position:absolute;left:64px;right:64px;top:196px">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:64px;line-height:1.14;padding-bottom:14px">Home for the holidays?<br><span style="color:{GREEN_L}">Your shop, on your phone.</span></div>
    </div>
    <div class="receipt" data-qa="mock"><img src="file://{A}receipt_owner_today.png"></div>
    <div style="position:absolute;left:48px;right:48px;top:1066px;height:96px;display:flex;align-items:center">{feats}</div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''


if __name__ == "__main__":
    name = "39_owners_home_holidays_tablet"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 420, "height": 900}, device_scale_factor=2)
        rh = OUT + "receipt.html"; open(rh, "w").write(RECEIPT)
        pg.goto("file://" + rh); pg.wait_for_timeout(300)
        pg.locator(".r").screenshot(path=A + "receipt_owner_today.png", omit_background=True)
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
