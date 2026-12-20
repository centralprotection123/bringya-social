"""Dec 23 posts (2 days to Christmas), v2 editorial style."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, route, A, NAVY, BLUE, LIME, INK
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-23"

def stores(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.kick{{position:absolute;left:72px;top:{y0+(280 if tall else 240)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.7}}
.big{{position:absolute;left:52px;top:{y0+(330 if tall else 280)}px;font-weight:900;font-size:330px;letter-spacing:-.075em;line-height:.9}}
.hh{{position:absolute;left:72px;top:{y0+(720 if tall else 650)}px;font-size:{88 if tall else 82}px;width:900px}}
.bar{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)+120}px;height:6px;background:{NAVY}}}
.pts{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)+10}px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:30px}}
.pts div{{font-weight:800;font-size:34px;letter-spacing:-.02em;line-height:1.15}}
.pts span{{display:block;font-weight:600;font-size:24px;opacity:.7;margin-top:8px;letter-spacing:0}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca/business</div>
<div class="kick">2 days to Christmas</div>
<div class="big">Today.</div>
<div class="h hh">That's when your customers want it.</div>
<div class="bar"></div>
<div class="pts"><div>Order in the app<span>Card at checkout</span></div><div>Tap Ready<span>A rider is sent</span></div><div>No monthly fee<span>Paid to your bank</span></div></div>"""
    return page(H, css, body)

def riders(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{right:-300px;top:{y0+200}px;width:1100px;height:1100px;background:radial-gradient(closest-side,rgba(21,76,254,.55),rgba(21,76,254,0))}}
.stack{{position:absolute;left:72px;top:{y0+(200 if tall else 150)}px;font-weight:900;font-size:{196 if tall else 176}px;letter-spacing:-.06em;line-height:.95}}
.stack span{{display:block}}
.stack .l{{color:{LIME}}}
.dot{{color:{BLUE}}}
.sub{{position:absolute;left:72px;width:880px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.78)}}
.kick{{position:absolute;left:72px;bottom:{(330 if tall else 64)+(140 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/become-a-rider</div>
<div class="abs glow"></div>
<div class="stack"><span>Pick up.</span><span>Drop off.</span><span class="l">PIN.</span><span>Paid.</span></div>
<div class="kick">Ride with BringYa</div>
<div class="k sub">Every delivery ends with a PIN and a photo. See the payout before you accept, go online when you want.</div>"""
    return page(H, css, body)

POSTS = [("1-stores-1000", stores), ("2-customers-1200", route), ("3-riders-1800", riders)]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
