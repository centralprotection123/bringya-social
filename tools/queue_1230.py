"""Dec 30 posts. Rotation: 12:00 delivery customers, 18:00 Carpool Captains (coming soon). Eve of New Year's Eve."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-30"

def customers(H):
    """bold type + 3D: NYE tomorrow."""
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{BLUE};color:#fff}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(200 if tall else 180)}px;font-size:{176 if tall else 150}px;letter-spacing:-.07em;line-height:.88}}
.hh em{{font-style:normal;color:{LIME}}}
.i1{{position:absolute;right:70px;top:{y0+(780 if tall else 600)}px;width:{250 if tall else 210}px;transform:rotate(12deg);filter:drop-shadow(0 30px 24px rgba(0,0,0,.35))}}
.i2{{position:absolute;right:{300 if tall else 260}px;top:{y0+(960 if tall else 760)}px;width:{190 if tall else 160}px;transform:rotate(-10deg);filter:drop-shadow(0 30px 24px rgba(0,0,0,.35))}}
.sub{{position:absolute;left:72px;width:{560 if tall else 520}px;top:{y0+(1220 if tall else 830)}px;color:rgba(255,255,255,.88)}}
.tail{{position:absolute;left:72px;top:{y0+(1110 if tall else 740)}px;font-weight:900;font-size:56px;letter-spacing:-.03em;color:{LIME}}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="kick">New Year's Eve is tomorrow</div>
<div class="h hh">Party<br>tomorrow?<br><em>Skip the<br>lineup.</em></div>
<img class="i1" src="{A}/3d/pizza_3d.png"><img class="i2" src="{A}/3d/shopping_bags_3d.png">
<div class="tail">From $9.99</div>
<div class="k sub">Snacks, groceries and last-minute gifts from local shops, same day across Edmonton.</div>"""
    return page(H, css, body)

def carpool_captains(H):
    """infographic: 3 steps, coming soon."""
    tall = H > 1500
    y0 = 250 if tall else 64
    st = y0 + (560 if tall else 520)
    gap = 240 if tall else 170
    steps = [("1", "Post your trip", "Edmonton to Calgary, Friday morning."),
             ("2", "Approve your passengers", "You choose who rides with you."),
             ("3", "Share the fuel costs", "Paid in the app. No cash, ever.")]
    rows = "".join(f'<div class="st" style="top:{st+i*gap}px"><div class="num">{n}</div><div><div class="t">{t}</div><div class="d">{d}</div></div></div>' for i,(n,t,d) in enumerate(steps))
    css = f"""
.c{{background:{INK};color:#fff}}
.soon{{position:absolute;left:72px;top:{y0+120}px;background:{LIME};color:{NAVY};font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.hh{{position:absolute;left:72px;top:{y0+190}px;font-size:{140 if tall else 108}px;letter-spacing:-.06em}}
.hh em{{font-style:normal;color:{LIME}}}
.rail{{position:absolute;left:115px;top:{st+50}px;height:{gap*2}px;border-left:6px dotted {LIME}}}
.st{{position:absolute;left:72px;right:72px;display:flex;gap:40px;align-items:flex-start}}
.num{{flex:none;width:92px;height:92px;border-radius:50%;background:{LIME};color:{NAVY};font-weight:900;font-size:48px;display:flex;align-items:center;justify-content:center}}
.t{{font-weight:900;font-size:{52 if tall else 48}px;letter-spacing:-.03em;margin-top:6px}}
.d{{font-size:{30 if tall else 28}px;color:rgba(255,255,255,.7);margin-top:6px}}
.car{{position:absolute;right:60px;top:{y0+(1130 if tall else 1020)}px;width:{260 if tall else 150}px;filter:drop-shadow(0 30px 24px rgba(0,0,0,.4))}}
.disc{{position:absolute;left:72px;right:{300 if tall else 260}px;bottom:{(330 if tall else 64)}px;font-size:{21 if tall else 19}px;line-height:1.4;color:rgba(255,255,255,.6)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="soon">Carpool · coming soon</div>
<div class="h hh">Empty seats?<br><em>Fill them.</em></div>
<div class="rail"></div>{rows}
<img class="car" src="{A}/3d/automobile_3d.png">
<div class="disc">BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", lambda H: photo_ed(H, "cafe-owners-open-sign", "50% 35%", "bringya.ca/business", "New Year's Eve is tomorrow",
   "Party orders", "are coming.",
   "Snacks, flowers, last-minute gifts. List your shop on BringYa and get same-day orders across Edmonton.")),
 ("2-customers-1200", customers),
 ("3-riders-1800", carpool_captains),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
