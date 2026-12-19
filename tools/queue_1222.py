"""Dec 22 posts (3 days to Christmas), v2 editorial style."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
from queue_1221 import photo_ed
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-22"

def stores(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    ic = f"{A}/bringya-icon.png"
    css = f"""
.c{{background:linear-gradient(165deg,#1E5BFF 0%,{BLUE} 50%,#0A2FB8 100%);color:#fff}}
.hh{{position:absolute;left:72px;top:{y0+140}px;font-size:{124 if tall else 116}px}}
.hh em{{font-style:normal;color:{LIME}}}
.n{{position:absolute;left:72px;right:72px;top:{y0+(600 if tall else 520)}px;background:rgba(255,255,255,.95);color:{NAVY};border-radius:40px;padding:36px 38px;box-shadow:0 30px 60px rgba(4,16,70,.4)}}
.row{{display:flex;gap:22px;align-items:center}}
.row img{{width:80px;height:80px;border-radius:20px}}
.meta{{flex:1;display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#55607f}}
.t{{font-size:44px;font-weight:800;letter-spacing:-.02em;margin-top:22px;line-height:1.15}}
.d{{font-size:30px;font-weight:600;color:#3C4A73;margin-top:10px}}
.btn{{margin-top:30px;display:inline-block;background:{LIME};color:{NAVY};font-weight:900;font-size:44px;letter-spacing:-.02em;padding:20px 56px;border-radius:999px}}
.sub{{position:absolute;left:72px;width:880px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.82)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/business</div>
<div class="h hh">New order.<br><em>Tap Ready.</em></div>
<div class="n"><div class="row"><img src="{ic}"><div class="meta"><span>BRINGYA SHOPS</span><span>now</span></div></div>
<div class="t">New order: 2 gift sets</div><div class="d">Paid by card · same-day delivery</div><div class="btn">Ready</div></div>
<div class="k sub">That's it. A rider is sent when you tap Ready. No monthly fee, paid to your bank. 3 days to Christmas.</div>"""
    return page(H, css, body)

def customers(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{NAVY};color:#fff}}
.glow{{left:-260px;top:{y0}px;width:1100px;height:1100px;background:radial-gradient(closest-side,rgba(21,76,254,.7),rgba(21,76,254,0))}}
.n{{position:absolute;left:30px;top:{y0+(40 if tall else 50)}px;font-weight:900;font-size:{820 if tall else 700}px;line-height:1;letter-spacing:-.08em;color:{LIME}}}
.lab{{position:absolute;right:72px;top:{y0+(220 if tall else 170)}px;text-align:right;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.6);line-height:1.5}}
.hh{{position:absolute;left:72px;top:{y0+(960 if tall else 800)}px;font-size:{108 if tall else 100}px}}
.sub{{position:absolute;left:72px;width:620px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.78)}}
.pr{{position:absolute;right:72px;bottom:{(330 if tall else 64)+10}px;font-weight:900;font-size:60px;letter-spacing:-.04em;color:{LIME};text-align:right}}
.pr small{{display:block;font-size:22px;font-weight:700;letter-spacing:0;color:#fff;opacity:.7}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="abs glow"></div><div class="n">3</div>
<div class="lab">Days to<br>Christmas</div>
<div class="h hh">Your gifts still<br>make it today.</div>
<div class="k sub">Same day across Edmonton, tracked live, PIN at the door.</div>
<div class="pr"><small>Starting from</small>$9.99</div>"""
    return page(H, css, body)

POSTS = [
 ("1-stores-1000", stores),
 ("2-customers-1200", customers),
 ("3-riders-1800", lambda H: photo_ed(H, "scooter-courier-motion-blur", "60% 50%", "bringya.ca/become-a-rider", "Ride with BringYa",
   "Busy week?", "Ride your way.",
   "Go online whenever you choose, see the payout before you accept, and get paid to your bank.")),
]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
