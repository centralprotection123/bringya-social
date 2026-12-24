"""Dec 27 posts. New rules from Dec 23: 'Captain' not rider, Carpool rotation (coming soon), no cash, DM Sans."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-27"

def carpool_parcel(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.soon{{position:absolute;left:72px;top:{y0+120}px;background:{NAVY};color:{LIME};font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.hh{{position:absolute;left:72px;top:{y0+190}px;font-size:{92 if tall else 90}px;letter-spacing:-.055em}}
.box{{position:absolute;right:40px;top:{y0+(620 if tall else 500)}px;width:{360 if tall else 300}px;transform:rotate(8deg);filter:drop-shadow(0 40px 30px rgba(10,22,64,.3))}}
.route{{position:absolute;left:72px;top:{y0+(660 if tall else 540)}px;width:560px}}
.st{{display:flex;gap:22px;align-items:flex-start;margin-bottom:{40 if tall else 30}px}}
.st i{{flex:none;width:30px;height:30px;border-radius:50%;background:{NAVY};margin-top:8px;box-shadow:0 0 0 8px rgba(10,22,64,.12)}}
.st b{{display:block;font-size:{42 if tall else 38}px;font-weight:800;letter-spacing:-.02em;line-height:1.15}}
.st span{{display:block;font-size:{26 if tall else 24}px;font-weight:600;opacity:.7;margin-top:6px}}
.disc{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)}px;font-size:{21 if tall else 19}px;line-height:1.4;opacity:.65}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca</div>
<div class="soon">Carpool · coming soon</div>
<div class="h hh">Parcel to Calgary?<br>Send it with someone<br>already going.</div>
<img class="box" src="{A}/3d/package_3d.png">
<div class="route">
 <div class="st"><i></i><div><b>Edmonton</b><span>A Captain is making the trip</span></div></div>
 <div class="st"><i></i><div><b>Your parcel rides along</b><span>Booked in the BringYa app</span></div></div>
 <div class="st"><i></i><div><b>Calgary</b><span>Shared trips between cities</span></div></div>
</div>
<div class="disc">BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.</div>"""
    return page(H, css, body)

def captains(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    ic = f"{A}/bringya-icon.png"
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{left:-200px;top:{y0+300}px;width:1480px;height:1000px;background:radial-gradient(closest-side,rgba(21,76,254,.55),rgba(21,76,254,0))}}
.kick{{position:absolute;left:72px;top:{y0+(170 if tall else 140)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(220 if tall else 190)}px;font-size:{136 if tall else 124}px}}
.hh em{{font-style:normal;color:{LIME}}}
.card{{position:absolute;left:72px;right:72px;top:{y0+(640 if tall else 560)}px;background:#fff;color:{NAVY};border-radius:40px;padding:38px 40px;box-shadow:0 30px 60px rgba(0,0,0,.4)}}
.row{{display:flex;gap:22px;align-items:center}}
.row img{{width:72px;height:72px;border-radius:18px}}
.meta{{flex:1;display:flex;justify-content:space-between;font-size:23px;font-weight:700;color:#55607f}}
.t{{font-size:44px;font-weight:800;letter-spacing:-.02em;margin-top:22px}}
.pay{{margin-top:14px;display:flex;justify-content:space-between;align-items:center;background:#F4F6FA;border-radius:22px;padding:22px 26px;font-size:28px;font-weight:700}}
.pay span{{color:{BLUE}}}
.btns{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:22px}}
.btns div{{text-align:center;font-weight:800;font-size:34px;padding:22px;border-radius:999px}}
.no{{background:#EEF1F7;color:#55607f}}
.yes{{background:{LIME};color:{NAVY}}}
.sub{{position:absolute;left:72px;width:880px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.78)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/become-a-rider</div>
<div class="abs glow"></div>
<div class="kick">Deliver with BringYa</div>
<div class="h hh">You see it.<br><em>You decide.</em></div>
<div class="card"><div class="row"><img src="{ic}"><div class="meta"><span>CAPTAIN MODE</span><span>now</span></div></div>
<div class="t">New delivery request</div>
<div class="pay">Payout <span>Shown before you accept</span></div>
<div class="btns"><div class="no">Decline</div><div class="yes">Accept</div></div></div>
<div class="k sub">Go online when you want. Paid to your bank after delivery.</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", lambda H: photo_ed(H, "shop-owner-serving-customer", "40% 35%", "bringya.ca/business", "After Christmas",
   "Holidays over?", "Orders aren't.",
   "Keep your shop open in the BringYa app this week. Customers order and pay by card; you tap Ready and a Captain delivers it the same day.")),
 ("2-customers-1200", carpool_parcel),
 ("3-riders-1800", captains),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
