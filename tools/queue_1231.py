"""Dec 31 (New Year's Eve). Rotation: 12:00 Carpool passengers (coming soon), 18:00 delivery Captains."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-31"

def stores(H):
    """app UI: stacked order notifications."""
    tall = H > 1500
    y0 = 250 if tall else 64
    nt = y0 + (580 if tall else 480)
    notes = [("Party snacks", "Ready by 4 pm", 0), ("Flowers for tonight", "Ready by 5 pm", 1), ("Last-minute gift", "Ready by 6 pm", 2)]
    cards = "".join(f'<div class="n" style="top:{nt+i*(190 if tall else 178)}px;left:{72+i*40}px"><div class="ic">🛍</div><div><div class="nl">BringYa · New order</div><div class="nt">{t}</div><div class="nd">{d}</div></div></div>' for t,d,i in notes)
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.7}}
.hh{{position:absolute;left:72px;top:{y0+(200 if tall else 180)}px;font-size:{130 if tall else 116}px;letter-spacing:-.06em}}
.n{{position:absolute;width:820px;display:flex;gap:28px;align-items:center;background:#fff;border-radius:34px;padding:28px 34px;box-shadow:0 30px 60px rgba(10,22,64,.18)}}
.ic{{flex:none;width:84px;height:84px;border-radius:22px;background:{BLUE};display:flex;align-items:center;justify-content:center;font-size:44px}}
.nl{{font-size:22px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;opacity:.5}}
.nt{{font-weight:900;font-size:40px;letter-spacing:-.02em}}
.nd{{font-size:26px;opacity:.65}}
.sub{{position:absolute;left:72px;width:900px;bottom:{(330 if tall else 64)+10}px}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca/business</div>
<div class="kick">New Year's Eve</div>
<div class="h hh">Last orders<br>of 2026.</div>
{cards}
<div class="k sub">Customers order from your shop in the BringYa app. Tap Ready and a Captain picks it up, same day.</div>"""
    return page(H, css, body)

def captains(H):
    """bold type + 3D."""
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{left:-300px;top:{y0+500}px;width:1300px;height:1000px;background:radial-gradient(closest-side,rgba(21,76,254,.55),rgba(21,76,254,0))}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.y{{position:absolute;left:52px;top:{y0+(200 if tall else 170)}px;font-weight:900;font-size:{380 if tall else 290}px;letter-spacing:-.08em;line-height:1;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(620 if tall else 480)}px;font-size:{140 if tall else 112}px;letter-spacing:-.06em}}
.sc{{position:absolute;right:50px;top:{y0+(1160 if tall else 770)}px;width:{300 if tall else 240}px;transform:rotate(-6deg);filter:drop-shadow(0 40px 30px rgba(0,0,0,.45))}}
.sub{{position:absolute;left:72px;width:{620 if tall else 600}px;top:{y0+(1220 if tall else 820)}px;color:rgba(255,255,255,.85)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/become-a-rider</div>
<div class="abs glow"></div>
<div class="kick">Captain with BringYa</div>
<div class="y">2027</div>
<div class="h hh">on your<br>schedule.</div>
<img class="sc" src="{A}/3d/motor_scooter_3d.png">
<div class="k sub">Deliver parcels and shop orders across Edmonton when it suits you. Sign up in the app.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", stores),
 ("2-customers-1200", lambda H: photo_ed(H, "edmonton-downtown-towers", "50% 50%", "bringya.ca", "Carpool · coming soon",
   "Going home after", "the holidays?",
   "Find a seat on a trip someone is already making. BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.")),
 ("3-riders-1800", captains),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
