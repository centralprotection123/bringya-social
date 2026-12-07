"""Realistic MuffinPOS post: real café photo with the REAL desktop POS screen warped onto the terminal,
a printed thermal receipt (same order as the real screen) in the foreground, headline + feature strip + CTA."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from composite import place_screen, patch_out
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ.get("MP_OUT", "/home/claude/work/realistic/")
os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

# ---------- 1. scene: real photo + real screen ----------
photo = Image.open(PH + "muffinpos-cafe-register-computer.jpg").convert("RGB")
# retouch small third-party labels (speaker logo, printer labels, tape-measure label)
photo = patch_out(photo, (842, 862, 876, 912), (900, 862, 934, 912))     # speaker side text
photo = patch_out(photo, (805, 885, 842, 912), (775, 885, 812, 912))     # orange gadget label
photo = patch_out(photo, (942, 949, 986, 975), (942, 985, 986, 1011))    # front printer label
photo = patch_out(photo, (1084, 932, 1138, 958), (1084, 905, 1138, 931)) # rear printer label
scene = place_screen(photo, Image.open(A + "Screenshot_desktop_POS.png"),
                     [(785, 385), (1130, 385), (997, 682), (652, 664)])
scene = scene.crop((380, 200, 1380, 1200)).resize((1080, 1080), Image.LANCZOS)
scene.save(A + "scene_cafe_terminal.jpg", quality=94)

# ---------- 2. receipt (same order as the real POS screen) ----------
RECEIPT = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:M;src:url(file://{MONO})}} @font-face{{font-family:M;src:url(file://{MONO_B});font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:420px;background:transparent}}
.r{{width:420px;background:#FBFAF6;padding:30px 28px 46px;font-family:M;color:#222;font-size:19px;line-height:1.45;
  clip-path:polygon(0 0,100% 0,100% 97%,95% 100%,90% 97%,85% 100%,80% 97%,75% 100%,70% 97%,65% 100%,60% 97%,55% 100%,50% 97%,45% 100%,40% 97%,35% 100%,30% 97%,25% 100%,20% 97%,15% 100%,10% 97%,5% 100%,0 97%)}}
.c{{text-align:center}} .b{{font-weight:700}} .row{{display:flex;justify-content:space-between}} hr{{border:0;border-top:2px dashed #999;margin:10px 0}}
.big{{font-size:26px}}
</style></head><body><div class="r">
<div class="c"><img src="file://{A}MuffinPOS_logo_mark.png" style="width:64px;height:auto;filter:grayscale(1) contrast(1.4)"></div>
<div class="c b big" style="margin-top:6px">MUFFIN BISTRO</div>
<div class="c">Downtown</div>
<hr>
<div class="row"><span>Order #7B4D-000003</span></div>
<div class="row"><span>Dine-in · Table 12</span></div>
<hr>
<div class="row"><span>2x Classic Burger</span><span>25.98</span></div>
<div class="row"><span>1x Catch of the Day</span><span>26.99</span></div>
<div class="row"><span>1x French Fries</span><span>4.49</span></div>
<div class="row"><span>   10% off</span><span>-0.50</span></div>
<div class="row"><span>2x Cola</span><span>5.98</span></div>
<hr>
<div class="row"><span>Subtotal</span><span>63.94</span></div>
<div class="row"><span>Line discounts</span><span>-0.50</span></div>
<div class="row"><span>Tax</span><span>3.17</span></div>
<div class="row b big" style="margin-top:6px"><span>TOTAL CAD</span><span>66.61</span></div>
<div class="row"><span>Card</span><span>66.61</span></div>
<hr>
<div class="c b">Thank you!</div>
</div></body></html>"""

# ---------- 3. post ----------
FEAT = [("Works offline", "M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0"),
        ("Thermal receipts", "M7 3h10v18l-2.5-1.5L12 21l-2.5-1.5L7 21zM9.5 8h5M9.5 12h5"),
        ("Kitchen display", "M3 5h18v11H3zM8 20h8M12 16v4"),
        ("Owner app", "M8 2h8a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1zM11 18h2")]


def post_html():
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:12px;flex:1;justify-content:center">
      <svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="{GREEN_L}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{p}"/></svg>
      <div data-qa="text" style="color:#fff;font-weight:600;font-size:23px;line-height:1.1">{t.replace(' ', '<br>', 1)}</div></div>''' for t, p in FEAT)
    css = BASE_CSS + """
    .scene { position:absolute; left:0; top:270px; width:1080px; height:1080px; background:url(file://%sscene_cafe_terminal.jpg) center/cover; }
    .fade { position:absolute; inset:0; background:linear-gradient(180deg, #08142C 0%%, #08142C 21%%, rgba(8,20,44,.75) 30%%, rgba(8,20,44,0) 44%%, rgba(8,20,44,0) 70%%, rgba(8,20,44,.85) 86%%, #08142C 100%%); }
    .receipt { position:absolute; left:100px; top:610px; width:250px; transform:rotate(-7deg); filter:drop-shadow(0 22px 26px rgba(0,0,0,.55)); }
    .receipt img { width:100%%; height:auto; display:block; }
    .receipt::after { content:''; position:absolute; inset:0; background:linear-gradient(100deg, rgba(0,0,0,.10), rgba(255,255,255,0) 30%%, rgba(0,0,0,.06) 70%%, rgba(255,255,255,.05)); }
    """ % A
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>
    <body style="--H:1350px;background:#08142C"><div class="scene"></div><div class="fade"></div>
    <div style="position:absolute;left:64px;top:64px;right:64px;display:flex;justify-content:space-between;align-items:center">
      <div class="logo" data-qa="mock"><img class="qa-img" src="file://{A}MuffinPOS_logo_full.png"></div>
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:26px;text-align:right;line-height:1.25">Built for busy<br><span style="color:{LIME}">counters</span></div>
    </div>
    <div style="position:absolute;left:64px;right:64px;top:196px">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:72px;line-height:1.12;padding-bottom:14px">Ring it up. Print it.<br><span style="color:{GREEN_L}">Keep selling offline.</span></div>
    </div>
    <div class="receipt" data-qa="mock"><img src="file://{A}receipt_muffin_bistro.png"></div>
    <div style="position:absolute;left:48px;right:48px;top:1062px;height:96px;display:flex;align-items:center;background:rgba(8,20,44,.0)">{feats}</div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 420, "height": 900}, device_scale_factor=2)
        rh = OUT + "receipt.html"; open(rh, "w").write(RECEIPT)
        pg.goto("file://" + rh); pg.wait_for_timeout(300)
        pg.locator(".r").screenshot(path=A + "receipt_muffin_bistro.png", omit_background=True)
        pg.close()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        h = OUT + "14_realistic_cafe.html"; open(h, "w").write(post_html())
        pg.goto("file://" + h); pg.wait_for_timeout(500)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + "MuffinPOS_14_realistic_cafe_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=93); os.remove(png)
        b.close()
    print(json.dumps(errs))
