"""Dec 26 posts (Boxing Day), v2 editorial style."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-26"

def stores(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{right:-300px;top:{y0+100}px;width:1100px;height:1100px;background:radial-gradient(closest-side,rgba(21,76,254,.6),rgba(21,76,254,0))}}
.kick{{position:absolute;left:72px;top:{y0+(250 if tall else 190)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.6)}}
.big{{position:absolute;left:62px;top:{y0+(300 if tall else 240)}px;font-weight:900;font-size:{200 if tall else 190}px;letter-spacing:-.065em;line-height:.88;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(720 if tall else 640)}px;font-size:{84 if tall else 78}px;width:900px}}
.bar{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)+120}px;height:4px;background:rgba(255,255,255,.25)}}
.pts{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)+10}px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:30px}}
.pts div{{font-weight:800;font-size:32px;letter-spacing:-.02em;line-height:1.15}}
.pts span{{display:block;font-weight:600;font-size:23px;opacity:.65;margin-top:8px;letter-spacing:0}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/business</div>
<div class="abs glow"></div>
<div class="kick">Dec 26</div>
<div class="big">Boxing<br>Day.</div>
<div class="h hh">Run the sale in store. And in the app.</div>
<div class="bar"></div>
<div class="pts"><div>Edit your items<span>Right in the app</span></div><div>Same-day delivery<span>Across Edmonton</span></div><div>No monthly fee<span>Paid to your bank</span></div></div>"""
    return page(H, css, body)

def customers(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    ic = f"{A}/bringya-icon.png"
    css = f"""
.c{{background:linear-gradient(160deg,#1E5BFF 0%,{BLUE} 45%,#0A2FB8 100%);color:#fff}}
.hh{{position:absolute;left:72px;top:{y0+140}px;font-size:{112 if tall else 104}px}}
.hh em{{font-style:normal;color:{LIME}}}
.stack{{position:absolute;left:72px;right:72px;top:{y0+(580 if tall else 480)}px;display:flex;flex-direction:column;gap:18px}}
.n{{display:flex;gap:22px;align-items:center;background:rgba(255,255,255,.93);color:{NAVY};border-radius:34px;padding:30px 34px;box-shadow:0 24px 50px rgba(4,16,70,.35)}}
.n.dim{{opacity:.55;transform:scale(.96)}}
.n img{{width:74px;height:74px;border-radius:18px;flex:none}}
.n .t{{flex:1}}
.n .r{{display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#55607f}}
.n b{{display:block;font-size:35px;font-weight:700;letter-spacing:-.01em;line-height:1.25;margin-top:4px}}
.sub{{position:absolute;left:72px;width:600px;bottom:{(330 if tall else 64)+10}px}}
.pr{{position:absolute;right:72px;bottom:{(330 if tall else 64)+10}px;font-weight:900;font-size:56px;letter-spacing:-.03em;color:{LIME};text-align:right}}
.pr small{{display:block;font-size:22px;font-weight:700;letter-spacing:0;color:#fff;opacity:.75}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="h hh">Wrong size?<br><em>Send it back today.</em></div>
<div class="stack">
 <div class="n dim"><img src="{ic}"><div class="t"><div class="r"><span>BRINGYA</span><span>10:14</span></div><b>Pickup booked. Price shown upfront.</b></div></div>
 <div class="n"><img src="{ic}"><div class="t"><div class="r"><span>BRINGYA</span><span>now</span></div><b>Delivered to the store. PIN matched, photo saved.</b></div></div>
</div>
<div class="k sub">Gift exchanges across Edmonton, same day. Up to 15 kg.</div>
<div class="pr"><small>Starting from</small>$9.99</div>"""
    return page(H, css, body)

def riders(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.hh{{position:absolute;left:72px;top:{y0+(170 if tall else 140)}px;font-size:{150 if tall else 140}px;letter-spacing:-.06em}}
.sw{{position:absolute;left:72px;right:72px;top:{y0+(720 if tall else 600)}px;height:220px;border-radius:999px;background:{NAVY}}}
.sw .lbl{{position:absolute;left:70px;top:0;line-height:220px;font-weight:900;font-size:64px;letter-spacing:-.04em;color:#fff}}
.sw .lbl em{{font-style:normal;color:{LIME}}}
.sw .knob{{position:absolute;right:20px;top:20px;width:180px;height:180px;border-radius:50%;background:{LIME}}}
.pts{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)+10}px;display:grid;grid-template-columns:1fr 1fr;gap:26px 40px}}
.pts div{{border-top:4px solid {NAVY};padding-top:18px;font-weight:800;font-size:40px;letter-spacing:-.02em;line-height:1.15}}
.pts span{{display:block;font-weight:600;font-size:26px;opacity:.7;margin-top:8px;letter-spacing:0}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca/become-a-rider</div>
<div class="h hh">Day off?<br>Ride a few<br>hours.</div>
<div class="sw"><div class="lbl">Rider mode <em>ON</em></div><div class="knob"></div></div>
<div class="pts"><div>See the payout first<span>Accept or decline</span></div><div>Paid to your bank<span>Or Interac where set up</span></div></div>"""
    return page(H, css, body)

POSTS = [("1-stores-1000", stores), ("2-customers-1200", customers), ("3-riders-1800", riders)]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
