"""CHRISTMAS50 promo ads: 50% off delivery, Dec 25-26. Two concepts, feed + story."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
OUT = pathlib.Path(__file__).parent.parent / "build" / "ads-christmas50"

def code_chip(size=44):
    return (f'<div style="display:inline-flex;align-items:center;gap:18px;border:4px dashed {LIME};border-radius:24px;padding:18px 30px">'
            f'<span style="font-size:22px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.75">Code</span>'
            f'<span style="font-size:{size}px;font-weight:900;letter-spacing:.04em;color:{LIME}">CHRISTMAS50</span></div>')

# A: the number
def big(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{left:-250px;top:{y0+80}px;width:1500px;height:1100px;background:radial-gradient(closest-side,rgba(21,76,254,.6),rgba(21,76,254,0))}}
.kick{{position:absolute;left:72px;top:{y0+(170 if tall else 140)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:rgba(255,255,255,.65)}}
.n{{position:absolute;left:44px;top:{y0+(200 if tall else 160)}px;font-weight:900;font-size:{430 if tall else 400}px;line-height:1;letter-spacing:-.08em;color:{LIME}}}
.n sup{{font-size:.45em;vertical-align:.95em;letter-spacing:-.02em}}
.off{{position:absolute;left:72px;top:{y0+(640 if tall else 580)}px;font-weight:900;font-size:{104 if tall else 96}px;letter-spacing:-.055em;line-height:.95}}
.chip{{position:absolute;left:72px;top:{y0+(900 if tall else 810)}px}}
.gift{{position:absolute;right:40px;top:{y0+(300 if tall else 250)}px;width:{280 if tall else 250}px;transform:rotate(10deg);filter:drop-shadow(0 40px 30px rgba(0,0,0,.45))}}
.terms{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)}px;font-size:{22 if tall else 20}px;line-height:1.4;color:rgba(255,255,255,.6)}}
.dates{{position:absolute;left:72px;bottom:{(330 if tall else 64)+(80 if tall else 70)}px;font-weight:800;font-size:34px;letter-spacing:-.01em}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="abs glow"></div>
<div class="kick">Holiday offer</div>
<div class="n">50<sup>%</sup></div>
<img class="gift" src="{A}/3d/wrapped_gift_3d.png">
<div class="off">off every<br>delivery.</div>
<div class="chip">{code_chip()}</div>
<div class="dates">Dec 25 and 26 only</div>
<div class="terms">Parcels and shop orders across Edmonton, same day. Enter the code at checkout in the BringYa app.</div>"""
    return page(H, css, body)

# B: the coupon
def ticket(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    tt = y0 + (560 if tall else 470)
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.hh{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:{124 if tall else 112}px;letter-spacing:-.06em}}
.t{{position:absolute;left:72px;right:72px;top:{tt}px;height:{520 if tall else 470}px;background:{NAVY};color:#fff;border-radius:40px;box-shadow:0 50px 80px rgba(10,22,64,.35)}}
.t:before,.t:after{{content:"";position:absolute;top:{(520 if tall else 470)//2-40}px;width:80px;height:80px;border-radius:50%;background:{LIME}}}
.t:before{{left:-40px}} .t:after{{right:-40px}}
.perf{{position:absolute;left:60px;right:60px;top:{(520 if tall else 470)//2}px;border-top:4px dashed rgba(255,255,255,.25)}}
.top{{position:absolute;left:60px;right:60px;top:44px;display:flex;justify-content:space-between;align-items:flex-start}}
.pc{{font-weight:900;font-size:{150 if tall else 136}px;letter-spacing:-.07em;line-height:.9;color:{LIME}}}
.pc small{{display:block;font-size:34px;letter-spacing:-.01em;color:#fff;margin-top:10px}}
.dt{{text-align:right;font-weight:800;font-size:28px;line-height:1.3;color:rgba(255,255,255,.8);margin-top:12px}}
.bot{{position:absolute;left:60px;right:60px;bottom:44px}}
.bot .l{{font-size:22px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.65}}
.bot .code{{font-weight:900;font-size:{92 if tall else 84}px;letter-spacing:.02em;color:{LIME};margin-top:6px}}
.sub{{position:absolute;left:72px;width:900px;bottom:{(330 if tall else 64)+10}px}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca</div>
<div class="h hh">A little gift<br>from us.</div>
<div class="t"><div class="top"><div class="pc">50% off<small>every delivery</small></div><div class="dt">Dec 25<br>and 26</div></div>
<div class="perf"></div>
<div class="bot"><div class="l">Use code at checkout</div><div class="code">CHRISTMAS50</div></div></div>
<div class="k sub">Parcels and shop orders across Edmonton, same day, in the BringYa app.</div>"""
    return page(H, css, body)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [("A-big-number", big), ("B-coupon", ticket)]:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-story.html").write_text(fn(1920))
    print("built")
