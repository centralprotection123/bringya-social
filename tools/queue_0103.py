"""Jan 3 2027 (Sunday). Rotation: 12:00 delivery customers, 18:00 Carpool Captains (coming soon)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2027-01-03"

def stores(H):
    """infographic: 3 steps for shops."""
    tall = H > 1500
    y0 = 250 if tall else 64
    st = y0 + (560 if tall else 470)
    gap = 250 if tall else 190
    steps = [("1", "Get listed", "Add your shop and products in the app."),
             ("2", "Customers order", "People across Edmonton find you and buy."),
             ("3", "Tap Ready", "A Captain picks it up and delivers same day.")]
    rows = "".join(f'<div class="st" style="top:{st+i*gap}px"><div class="num">{n}</div><div><div class="t">{t}</div><div class="d">{d}</div></div></div>' for i,(n,t,d) in enumerate(steps))
    css = f"""
.c{{background:{NAVY};color:#fff}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(200 if tall else 180)}px;font-size:{128 if tall else 112}px;letter-spacing:-.06em}}
.hh em{{font-style:normal;color:{LIME}}}
.rail{{position:absolute;left:115px;top:{st+50}px;height:{gap*2}px;border-left:6px dotted {LIME}}}
.st{{position:absolute;left:72px;right:72px;display:flex;gap:40px;align-items:flex-start}}
.num{{flex:none;width:92px;height:92px;border-radius:50%;background:{LIME};color:{NAVY};font-weight:900;font-size:48px;display:flex;align-items:center;justify-content:center}}
.t{{font-weight:900;font-size:{56 if tall else 50}px;letter-spacing:-.03em;margin-top:4px}}
.d{{font-size:{31 if tall else 28}px;color:rgba(255,255,255,.72);margin-top:6px}}
.foot{{position:absolute;left:72px;bottom:{(330 if tall else 64)+10}px;font-weight:800;font-size:34px;color:{LIME}}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/business</div>
<div class="kick">For Edmonton shops</div>
<div class="h hh">Sell online<br><em>in 3 steps.</em></div>
<div class="rail"></div>{rows}
<div class="foot">No monthly fee.</div>"""
    return page(H, css, body)

def carpool_captains(H):
    """bold type + 3D car."""
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.soon{{position:absolute;left:72px;top:{y0+120}px;background:{NAVY};color:{LIME};font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.n{{position:absolute;left:52px;top:{y0+(190 if tall else 170)}px;font-weight:900;font-size:{600 if tall else 400}px;line-height:.9;letter-spacing:-.08em;color:{BLUE}}}
.hh{{position:absolute;left:72px;top:{y0+(760 if tall else 540)}px;font-size:{140 if tall else 110}px;letter-spacing:-.06em}}
.car{{position:absolute;right:50px;top:{y0+(330 if tall else 230)}px;width:{360 if tall else 320}px;transform:rotate(-6deg);filter:drop-shadow(0 40px 30px rgba(10,22,64,.35))}}
.sub{{position:absolute;left:72px;width:900px;top:{y0+(1100 if tall else 800)}px}}
.disc{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)}px;font-size:{21 if tall else 19}px;line-height:1.4;opacity:.75}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca</div>
<div class="soon">Carpool · coming soon</div>
<div class="n">3</div>
<img class="car" src="{A}/3d/automobile_3d.png">
<div class="h hh">empty seats.<br>One trip.</div>
<div class="k sub">Driving between cities anyway? Offer your seats and share the fuel costs as a BringYa Captain.</div>
<div class="disc">BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", stores),
 ("2-customers-1200", lambda H: photo_ed(H, "courier-hands-box-to-woman-at-door", "50% 40%", "bringya.ca", "Sunday reset",
   "Stay in.", "We'll bring it.",
   "Groceries, essentials and parcels from local shops, same day across Edmonton.", "From $9.99")),
 ("3-riders-1800", carpool_captains),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
