"""Dec 20 posts in the v2 editorial style (ads_v2 helpers)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
OUT = pathlib.Path(__file__).parent.parent / "build" / "2026-12-20"

def stores(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{right:-300px;top:{y0+40}px;width:1100px;height:1100px;background:radial-gradient(closest-side,rgba(21,76,254,.6),rgba(21,76,254,0))}}
.n{{position:absolute;right:90px;top:{y0+(60 if tall else 10)}px;font-weight:900;font-size:{900 if tall else 820}px;line-height:1;letter-spacing:-.08em;color:{LIME}}}
.lab{{position:absolute;left:72px;top:{y0+(200 if tall else 150)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.6);width:300px;line-height:1.5}}
.hh{{position:absolute;left:72px;top:{y0+(920 if tall else 760)}px;font-size:{112 if tall else 104}px;width:940px}}
.sub{{position:absolute;left:72px;width:880px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.75)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca/business</div>
<div class="abs glow"></div><div class="n">5</div>
<div class="lab">Days to<br>Christmas</div>
<div class="h hh">Take Christmas<br>orders online.</div>
<div class="k sub">List your gifts on BringYa today. Tap Ready when it's packed and a rider delivers it the same day. No monthly fee.</div>"""
    return page(H, css, body)

def customers(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    pw = 520 if tall else 470
    css = f"""
.c{{background:{BLUE};color:#fff}}
.hh{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:{132 if tall else 124}px}}
.hh em{{font-style:normal;color:{LIME}}}
.ph{{position:absolute;right:-40px;top:{y0+(560 if tall else 440)}px;width:{pw}px;padding:16px;border-radius:70px;background:#0B1B4D;transform:rotate(-8deg);box-shadow:0 60px 90px rgba(4,16,70,.5)}}
.ph img{{width:100%;display:block;border-radius:56px}}
.list{{position:absolute;left:72px;top:{y0+(620 if tall else 500)}px;display:flex;flex-direction:column;gap:30px;font-weight:800;font-size:{44 if tall else 40}px;letter-spacing:-.02em}}
.list span{{display:flex;align-items:center;gap:18px}}
.list span:before{{content:"";width:18px;height:18px;border-radius:50%;background:{LIME};flex:none}}
.sub{{position:absolute;left:72px;width:430px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.8)}}
.pr{{position:absolute;left:72px;bottom:{(330 if tall else 64)+(150 if tall else 140)}px;font-weight:900;font-size:64px;letter-spacing:-.04em;color:{LIME}}}
.pr small{{display:block;font-size:24px;font-weight:700;letter-spacing:0;color:#fff;opacity:.8}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="h hh">Sunday.<br><em>Stay in.</em></div>
<div class="list"><span>Last gifts</span><span>Groceries</span><span>Pharmacy</span><span>A parcel to family</span></div>
<div class="ph"><img src="{A}/screens/customer-home.png"></div>
<div class="pr"><small>Same day, starting from</small>$9.99</div>
<div class="k sub">From local shops across Edmonton, to your door.</div>"""
    return page(H, css, body)

def riders(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.hh{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:{128 if tall else 120}px}}
.sw{{position:absolute;left:72px;right:72px;top:{y0+(620 if tall else 480)}px;height:260px;border-radius:999px;background:{NAVY};box-shadow:0 40px 70px rgba(11,27,77,.3)}}
.sw .lbl{{position:absolute;left:80px;top:0;line-height:260px;font-weight:900;font-size:76px;letter-spacing:-.04em;color:#fff}}
.sw .lbl em{{font-style:normal;color:{LIME}}}
.sw .knob{{position:absolute;right:22px;top:22px;width:216px;height:216px;border-radius:50%;background:{LIME};box-shadow:0 0 0 14px rgba(221,251,51,.18)}}
.cap{{position:absolute;left:72px;top:{y0+(620 if tall else 480)+300}px;font-size:28px;font-weight:700;opacity:.65}}
.pts{{position:absolute;left:72px;right:72px;top:{y0+(620 if tall else 480)+(440 if tall else 400)}px;display:grid;grid-template-columns:1fr 1fr;gap:26px 40px}}
.pts div{{border-top:4px solid {NAVY};padding-top:18px;font-weight:800;font-size:44px;letter-spacing:-.02em;line-height:1.15}}
.pts span{{display:block;font-weight:600;font-size:28px;opacity:.7;margin-top:8px;letter-spacing:0}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca/become-a-rider</div>
<div class="h hh">Your hours.<br>Your call.</div>
<div class="sw"><div class="lbl">Rider mode <em>ON</em></div><div class="knob"></div></div>
<div class="cap">Same BringYa app. Flip it on when you want to earn.</div>
<div class="pts"><div>See the payout first<span>Accept or decline</span></div><div>Paid to your bank<span>Or Interac where set up</span></div></div>"""
    return page(H, css, body)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [("1-stores-1000", stores), ("2-customers-1200", customers), ("3-riders-1800", riders)]:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
