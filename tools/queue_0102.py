"""Jan 2 2027 (first Saturday). Rotation: 12:00 Carpool passengers (coming soon), 18:00 delivery Captains."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2027-01-02"

def carpool(H):
    """bold type: YEG -> YYC."""
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{BLUE};color:#fff}}
.soon{{position:absolute;left:72px;top:{y0+120}px;background:{LIME};color:{NAVY};font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.code{{position:absolute;left:58px;top:{y0+(220 if tall else 190)}px;font-weight:900;font-size:{300 if tall else 270}px;letter-spacing:-.07em;line-height:.86;color:{LIME}}}
.code span{{display:block}}
.arr{{position:absolute;left:84px;top:{y0+(480 if tall else 430)}px;font-weight:900;font-size:110px;color:#fff;line-height:1}}
.car{{position:absolute;right:60px;top:{y0+(380 if tall else 330)}px;width:{300 if tall else 260}px;transform:scaleX(-1) rotate(-4deg);filter:drop-shadow(0 40px 30px rgba(10,22,64,.45))}}
.hh{{position:absolute;left:72px;top:{y0+(960 if tall else 805)}px;font-size:{110 if tall else 92}px;letter-spacing:-.055em}}
.sub{{position:absolute;left:72px;width:880px;top:{y0+(1100 if tall else 915)}px;color:rgba(255,255,255,.9)}}
.disc{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)}px;font-size:{21 if tall else 19}px;line-height:1.4;color:rgba(255,255,255,.7)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="soon">Carpool · coming soon</div>
<div class="code"><span>YEG</span><span style="margin-top:{150 if tall else 130}px">YYC</span></div>
<div class="arr">↓</div>
<img class="car" src="{A}/3d/automobile_3d.png">
<div class="h hh">Share the trip.</div>
<div class="k sub">Find a seat with someone already going your way, or post a request.</div>
<div class="disc">BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", lambda H: photo_ed(H, "florist-hands-bouquet-to-customer", "50% 40%", "bringya.ca/business", "First Saturday of 2027",
   "Your shop,", "on every phone.",
   "Flowers, gifts and everyday shopping. List your shop on BringYa and get same-day orders across Edmonton.")),
 ("2-customers-1200", carpool),
 ("3-riders-1800", lambda H: photo_ed(H, "rider-on-scooter-checking-phone", "50% 40%", "bringya.ca/become-a-rider", "Captain with BringYa",
   "Weekend plans?", "Go online.",
   "Deliver parcels and shop orders across Edmonton as a BringYa Captain. Sign up in the app.")),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
