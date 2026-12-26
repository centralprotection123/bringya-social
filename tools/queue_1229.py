"""Dec 29 posts. Rotation: 12:00 Carpool passengers (coming soon), 18:00 delivery Captains."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-29"

def stores(H):
    """bold type + 3D: quiet week between holidays."""
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{NAVY};color:#fff}}
.glow{{right:-300px;top:{y0+300}px;width:1100px;height:1100px;background:radial-gradient(closest-side,rgba(21,76,254,.55),rgba(21,76,254,0))}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(200 if tall else 180)}px;font-size:{180 if tall else 138}px;letter-spacing:-.065em;line-height:.9}}
.hh em{{font-style:normal;color:{LIME}}}
.bags{{position:absolute;right:60px;top:{y0+(1020 if tall else 620)}px;width:{360 if tall else 290}px;transform:rotate(-8deg);filter:drop-shadow(0 40px 30px rgba(0,0,0,.45))}}
.sub{{position:absolute;left:72px;width:{600 if tall else 560}px;top:{y0+(1080 if tall else 690)}px;color:rgba(255,255,255,.85)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/business</div>
<div class="abs glow"></div>
<div class="kick">The week after Christmas</div>
<div class="h hh">Quiet<br>in store?<br><em>Busy<br>online.</em></div>
<img class="bags" src="{A}/3d/shopping_bags_3d.png">
<div class="k sub">People are home and ordering in. List your shop on BringYa and send same-day orders across Edmonton.</div>"""
    return page(H, css, body)

def carpool_passengers(H):
    """app UI: seat search card, no prices."""
    tall = H > 1500
    y0 = 250 if tall else 64
    ct = y0 + (640 if tall else 540)
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.soon{{position:absolute;left:72px;top:{y0+120}px;background:{NAVY};color:{LIME};font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.hh{{position:absolute;left:72px;top:{y0+190}px;font-size:{124 if tall else 112}px;letter-spacing:-.06em}}
.card{{position:absolute;left:72px;right:72px;top:{ct}px;background:#fff;border-radius:40px;padding:44px 48px;box-shadow:0 50px 80px rgba(10,22,64,.25)}}
.row{{display:flex;align-items:center;gap:26px}}
.dot{{width:26px;height:26px;border-radius:50%;border:6px solid {BLUE}}}
.dot.e{{background:{BLUE}}}
.city{{font-weight:900;font-size:48px;letter-spacing:-.03em}}
.lbl{{font-size:20px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.5}}
.line{{margin:8px 0 8px 12px;height:60px;border-left:5px dotted {BLUE}}}
.meta{{display:flex;gap:16px;margin-top:34px}}
.meta div{{background:#EEF2FF;border-radius:18px;padding:16px 22px;font-weight:800;font-size:28px}}
.btn{{margin-top:34px;background:{BLUE};color:#fff;border-radius:22px;text-align:center;padding:26px;font-weight:800;font-size:34px}}
.disc{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)}px;font-size:{21 if tall else 19}px;line-height:1.4;opacity:.75}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca</div>
<div class="soon">Carpool · coming soon</div>
<div class="h hh">Need a seat<br>to Calgary?</div>
<div class="card">
 <div class="row"><div class="dot"></div><div><div class="lbl">From</div><div class="city">Edmonton</div></div></div>
 <div class="line"></div>
 <div class="row"><div class="dot e"></div><div><div class="lbl">To</div><div class="city">Calgary</div></div></div>
 <div class="meta"><div>Friday</div><div>1 seat</div></div>
 <div class="btn">Find a seat</div>
</div>
<div class="disc">Find a seat on a trip someone is already making, or post a request. BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", stores),
 ("2-customers-1200", carpool_passengers),
 ("3-riders-1800", lambda H: photo_ed(H, "winter-delivery-snowy-street", "50% 40%", "bringya.ca/become-a-rider", "Captain with BringYa",
   "Your hours.", "Your call.",
   "Deliver parcels and shop orders across Edmonton when it suits you. Go online, see the request, decide.")),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
