"""Dec 28 posts. Rotation: 12:00 delivery, 18:00 Carpool Captains (coming soon)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-28"

def stores(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    pw = 520 if tall else 460
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.7}}
.hh{{position:absolute;left:72px;top:{y0+(200 if tall else 180)}px;font-size:{124 if tall else 116}px;letter-spacing:-.06em}}
.ph{{position:absolute;right:-30px;top:{y0+(600 if tall else 500)}px;width:{pw}px;padding:16px;border-radius:70px;background:{NAVY};transform:rotate(7deg);box-shadow:0 60px 90px rgba(10,22,64,.35)}}
.ph img{{width:100%;display:block;border-radius:56px}}
.list{{position:absolute;left:72px;top:{y0+(660 if tall else 560)}px;display:flex;flex-direction:column;gap:{34 if tall else 28}px;width:480px}}
.list div{{border-top:4px solid {NAVY};padding-top:14px;font-weight:800;font-size:{38 if tall else 34}px;letter-spacing:-.02em;line-height:1.15}}
.list span{{display:block;font-weight:600;font-size:{25 if tall else 23}px;opacity:.7;margin-top:6px;letter-spacing:0}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca/business</div>
<div class="kick">Before the new year</div>
<div class="h hh">New year.<br>New customers.</div>
<div class="list"><div>Get listed<span>Your shop in the BringYa app</span></div><div>Same-day delivery<span>A Captain is sent when you tap Ready</span></div><div>No monthly fee<span>Paid to your bank</span></div></div>
<div class="ph"><img src="{A}/screens/customer-home.png"></div>"""
    return page(H, css, body)

def carpool_captains(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{BLUE};color:#fff}}
.soon{{position:absolute;left:72px;top:{y0+120}px;background:{LIME};color:{NAVY};font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.hh{{position:absolute;left:72px;top:{y0+190}px;font-size:{150 if tall else 136}px;letter-spacing:-.065em;line-height:.9}}
.hh em{{font-style:normal;color:{LIME}}}
.road{{position:absolute;left:0;right:0;top:{y0+(830 if tall else 690)}px;height:120px}}
.car{{position:absolute;left:600px;top:{y0+(720 if tall else 585)}px;width:{230 if tall else 200}px;filter:drop-shadow(0 30px 24px rgba(0,0,0,.35))}}
.sub{{position:absolute;left:72px;width:880px;top:{y0+(1000 if tall else 840)}px;color:rgba(255,255,255,.88)}}
.disc{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)}px;font-size:{21 if tall else 19}px;line-height:1.4;color:rgba(255,255,255,.65)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="soon">Carpool · coming soon</div>
<div class="h hh">Driving to<br>Calgary<br><em>anyway?</em></div>
<svg class="road" viewBox="0 0 1080 120"><path d="M-20 70 L1100 70" stroke="{LIME}" stroke-width="14" stroke-linecap="round" stroke-dasharray="2 30"/></svg>
<img class="car" src="{A}/3d/automobile_3d.png">
<div class="k sub">Offer your empty seats to people going the same way, and share the fuel costs. As a BringYa Captain, you pick the trip.</div>
<div class="disc">BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", stores),
 ("2-customers-1200", lambda H: photo_ed(H, "woman-at-door-with-grocery-bags", "50% 35%", "bringya.ca", "After the holidays",
   "Fridge empty?", "Skip the drive.",
   "Groceries from local stores, same day to your door, with a PIN at handoff.", "From $9.99")),
 ("3-riders-1800", carpool_captains),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
