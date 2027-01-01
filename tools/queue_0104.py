"""Jan 4 2027 (first Monday back). Rotation: 12:00 Carpool passengers (coming soon), 18:00 delivery Captains."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
OUT = pathlib.Path(__file__).parent.parent / "build" / "2027-01-04"

def stores(H):
    """bold type + 3D package."""
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{right:-300px;top:{y0+200}px;width:1200px;height:1100px;background:radial-gradient(closest-side,rgba(21,76,254,.6),rgba(21,76,254,0))}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(200 if tall else 180)}px;font-size:{172 if tall else 146}px;letter-spacing:-.07em;line-height:.88}}
.hh em{{font-style:normal;color:{LIME}}}
.pk{{position:absolute;right:60px;top:{y0+(1000 if tall else 760)}px;width:{320 if tall else 250}px;transform:rotate(8deg);filter:drop-shadow(0 40px 30px rgba(0,0,0,.45))}}
.sub{{position:absolute;left:72px;width:{600 if tall else 580}px;top:{y0+(1060 if tall else 810)}px;color:rgba(255,255,255,.85)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/business</div>
<div class="abs glow"></div>
<div class="kick">First Monday of 2027</div>
<div class="h hh">Back to<br>business.<br><em>Back to<br>orders.</em></div>
<img class="pk" src="{A}/3d/package_3d.png">
<div class="k sub">List your Edmonton shop on BringYa and send same-day orders across the city. No monthly fee.</div>"""
    return page(H, css, body)

def carpool(H):
    """infographic: two ways to get a seat."""
    tall = H > 1500
    y0 = 250 if tall else 64
    ct = y0 + (560 if tall else 470)
    ch = 330 if tall else 270
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.soon{{position:absolute;left:72px;top:{y0+120}px;background:{NAVY};color:{LIME};font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.hh{{position:absolute;left:72px;top:{y0+190}px;font-size:{124 if tall else 110}px;letter-spacing:-.06em}}
.o{{position:absolute;left:72px;right:72px;height:{ch-40}px;border-radius:36px;padding:40px 46px;box-sizing:border-box}}
.o1{{top:{ct}px;background:{NAVY};color:#fff}}
.o2{{top:{ct+ch}px;background:#fff;color:{NAVY}}}
.l{{font-size:22px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;opacity:.6}}
.t{{font-weight:900;font-size:{62 if tall else 54}px;letter-spacing:-.03em;margin-top:10px}}
.d{{font-size:{31 if tall else 28}px;margin-top:10px;opacity:.75}}
.disc{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)}px;font-size:{21 if tall else 19}px;line-height:1.4;opacity:.75}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca</div>
<div class="soon">Carpool · coming soon</div>
<div class="h hh">Two ways to<br>get a seat.</div>
<div class="o o1"><div class="l">Option 1</div><div class="t">Book a seat</div><div class="d">Pick a trip a Captain has already posted.</div></div>
<div class="o o2"><div class="l">Option 2</div><div class="t">Post a request</div><div class="d">A Captain going your way can pick it up.</div></div>
<div class="disc">BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.</div>"""
    return page(H, css, body)

def captains(H):
    """app UI: delivery request card, no payout."""
    tall = H > 1500
    y0 = 250 if tall else 64
    ct = y0 + (560 if tall else 470)
    css = f"""
.c{{background:{BLUE};color:#fff}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(200 if tall else 180)}px;font-size:{124 if tall else 110}px;letter-spacing:-.06em}}
.hh em{{font-style:normal;color:{LIME}}}
.card{{position:absolute;left:72px;right:72px;top:{640 if tall else ct}px;{'zoom:1.2;left:60px;right:60px;' if tall else ''}background:#fff;color:{NAVY};border-radius:40px;padding:{48 if tall else 40}px 48px;box-shadow:0 50px 80px rgba(10,22,64,.35)}}
.lbl{{font-size:22px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.5}}
.big{{font-weight:900;font-size:{54 if tall else 48}px;letter-spacing:-.03em;margin-top:6px}}
.r{{display:flex;align-items:center;gap:22px;margin-top:{30 if tall else 24}px}}
.dot{{width:22px;height:22px;border-radius:50%;border:5px solid {BLUE};flex:none}}
.dot.e{{background:{BLUE}}}
.p{{font-size:{34 if tall else 31}px;font-weight:700}}
.btns{{display:flex;gap:18px;margin-top:{40 if tall else 30}px}}
.btns div{{flex:1;text-align:center;border-radius:22px;padding:24px;font-weight:800;font-size:32px}}
.sk{{background:#EEF1F8}}
.ac{{background:{BLUE};color:#fff}}
.sub{{position:absolute;left:72px;width:900px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.88)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/become-a-rider</div>
<div class="kick">Captain with BringYa</div>
<div class="h hh">See the request.<br><em>Then decide.</em></div>
<div class="card"><div class="lbl">New request</div><div class="big">Parcel · Small</div>
<div class="r"><div class="dot"></div><div class="p">Old Strathcona</div></div>
<div class="r"><div class="dot e"></div><div class="p">Downtown Edmonton</div></div>
<div class="btns"><div class="sk">Skip</div><div class="ac">Accept</div></div></div>
<div class="k sub">Deliver parcels and shop orders across Edmonton when it suits you. Sign up in the app.</div>"""
    return page(H, css, body)

POSTS = [("1-stores-1000", stores), ("2-customers-1200", carpool), ("3-riders-1800", captains)]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
