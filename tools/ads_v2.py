"""BringYa ad concepts v2: idea-led, editorial layouts (no cards/pills/badges)."""
import pathlib
OUT = pathlib.Path(__file__).parent.parent / "build" / "ads-v2"
A = "../../brand"
NAVY, BLUE, LIME, INK = "#0A1640", "#154CFE", "#DCFC33", "#0A1640"

BASE = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:%(H)dpx;overflow:hidden}
body{font-family:"DM Sans",sans-serif;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.c{position:relative;width:1080px;height:%(H)dpx;overflow:hidden}
.abs{position:absolute}
.logo{position:absolute;left:72px;top:%(T)dpx;z-index:20}
.logo.badge{background:#fff;border-radius:18px;padding:13px 20px}
.logo img{width:190px;display:block}
.url{position:absolute;right:72px;top:%(T)dpx;z-index:20;font-weight:700;font-size:28px;letter-spacing:-.01em;line-height:62px}
.h{font-weight:900;letter-spacing:-.055em;line-height:.9}
.k{font-weight:600;font-size:30px;letter-spacing:-.01em;line-height:1.3}
.fine{position:absolute;left:72px;right:72px;bottom:%(B)dpx;display:flex;justify-content:space-between;align-items:flex-end;font-size:25px;font-weight:600;z-index:20}
"""

def page(H, css, body):
    tall = H > 1500
    v = dict(H=H, T=250 if tall else 64, B=330 if tall else 64)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE % v}{css}</style></head>'
            f'<body><div class="c">{body}</div></body></html>')

def logo(dark):
    return f'<div class="logo{" badge" if dark else ""}"><img class="logo-plain" src="{A}/bringya-logo.png"></div>'

# 1 ── PIN: the ownable idea. Giant code, nothing else competes.
def pin(H):
    tall = H > 1500
    top = 560 if tall else 250
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{left:-200px;top:{top-260}px;width:1480px;height:900px;background:radial-gradient(closest-side,rgba(21,76,254,.55),rgba(21,76,254,0));}}
.code{{position:absolute;left:72px;right:72px;top:{top}px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px}}
.d{{height:300px;border-radius:44px;background:rgba(255,255,255,.06);border:3px solid rgba(255,255,255,.14);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:230px;letter-spacing:-.04em;color:{LIME}}}
.d.on{{border-color:{LIME};box-shadow:0 0 0 10px rgba(221,251,51,.12)}}
.lab{{position:absolute;left:72px;top:{top-70}px;font-size:28px;font-weight:700;color:rgba(255,255,255,.6);letter-spacing:.14em;text-transform:uppercase}}
.hh{{position:absolute;left:72px;right:72px;top:{top+(420 if tall else 400)}px;font-size:{124 if tall else 136}px}}
.hh em{{font-style:normal;color:{LIME}}}
.sub{{position:absolute;left:72px;width:860px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.72)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="abs glow"></div>
<div class="lab">Delivery PIN</div>
<div class="code"><div class="d on">4</div><div class="d on">7</div><div class="d on">2</div><div class="d on">9</div></div>
<div class="h hh">Handed to you.<br><em>Not the porch.</em></div>
<div class="k sub">Every BringYa delivery ends with your PIN and a photo. Same day across Edmonton, starting from $9.99.</div>"""
    return page(H, css, body)

# 2 ── Route: gift travels the map, the person doesn't.
def route(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.hh{{position:absolute;left:72px;top:{y0+130}px;font-size:{112 if tall else 104}px;width:960px}}
.map{{position:absolute;left:0;top:{y0+470 if tall else y0+420}px;width:1080px;height:{760 if tall else 640}px}}
.sub{{position:absolute;left:72px;width:520px;bottom:{(330 if tall else 64)+70}px}}
.tag{{position:absolute;font-weight:800;font-size:30px;padding:14px 24px;border-radius:999px;background:{NAVY};color:#fff;white-space:nowrap}}
.gift{{position:absolute;width:250px;filter:drop-shadow(0 30px 24px rgba(11,27,77,.35))}}
"""
    mh = 760 if tall else 640
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca</div>
<div class="h hh">Can't make it over?<br>Your gift can.</div>
<svg class="map" viewBox="0 0 1080 {mh}">
 <g stroke="{NAVY}" stroke-opacity=".08" stroke-width="22" fill="none" stroke-linecap="round">
  <path d="M-20 {mh*.25} L1100 {mh*.18}"/><path d="M-20 {mh*.62} L1100 {mh*.7}"/><path d="M260 -20 L330 {mh+20}"/><path d="M760 -20 L700 {mh+20}"/></g>
 <path d="M150 {mh-110} C 360 {mh-110}, 300 {mh*.52}, 540 {mh*.48} S 820 {mh*.2}, 930 {mh*.16}" stroke="{BLUE}" stroke-width="16" fill="none" stroke-linecap="round" stroke-dasharray="2 34"/>
 <path d="M150 {mh-110} C 360 {mh-110}, 300 {mh*.52}, 540 {mh*.48}" stroke="{BLUE}" stroke-width="16" fill="none" stroke-linecap="round"/>
 <circle cx="150" cy="{mh-110}" r="26" fill="{NAVY}"/><circle cx="150" cy="{mh-110}" r="10" fill="{LIME}"/>
 <circle cx="930" cy="{mh*.16}" r="40" fill="{BLUE}"/><circle cx="930" cy="{mh*.16}" r="15" fill="#fff"/>
</svg>
<img class="gift" src="{A}/3d/wrapped_gift_3d.png" style="left:420px;top:{(y0+470 if tall else y0+420)+int(mh*.48)-200}px">
<div class="tag" style="left:96px;top:{(y0+470 if tall else y0+420)+mh-210}px;background:#fff;color:{NAVY}">You</div>
<div class="tag" style="right:72px;top:{(y0+470 if tall else y0+420)+int(mh*.16)-130}px">Mom's place</div>
<div class="k sub">Same day across Edmonton. Track it live and send her the link.</div>
<div class="fine" style="justify-content:flex-end"><span style="font-weight:800;font-size:34px">From $9.99</span></div>"""
    return page(H, css, body)

# 3 ── Forgot it: the lock-screen moment, real-feeling notifications.
def forgot(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:linear-gradient(160deg,#1E5BFF 0%,{BLUE} 45%,#0A2FB8 100%);color:#fff}}
.hh{{position:absolute;left:72px;top:{y0+140}px;font-size:{128 if tall else 120}px}}
.hh em{{font-style:normal;color:{LIME}}}
.stack{{position:absolute;left:72px;right:72px;top:{y0+(560 if tall else 470)}px;display:flex;flex-direction:column;gap:18px}}
.n{{display:flex;gap:22px;align-items:center;background:rgba(255,255,255,.93);color:#0B1B4D;border-radius:34px;padding:32px 34px;box-shadow:0 24px 50px rgba(4,16,70,.35)}}
.n.dim{{opacity:.55;transform:scale(.96)}}
.n img{{width:74px;height:74px;border-radius:18px;flex:none}}
.n .t{{flex:1}}
.n .r{{display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#55607f}}
.n b{{display:block;font-size:36px;font-weight:700;letter-spacing:-.01em;line-height:1.25;margin-top:4px;color:#0B1B4D}}
.keys{{position:absolute;right:40px;top:{y0+(1130 if tall else 950)}px;width:240px;transform:rotate(-12deg);filter:drop-shadow(0 30px 30px rgba(0,0,0,.35))}}
.sub{{position:absolute;left:72px;width:600px;bottom:{(330 if tall else 64)+70}px}}
"""
    ic = f"{A}/bringya-icon.png"
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="h hh">Forgot it?<br><em>We'll bring it.</em></div>
<div class="stack">
 <div class="n dim"><img src="{ic}"><div class="t"><div class="r"><span>BRINGYA</span><span>12:41</span></div><b>Pickup booked. Price confirmed upfront.</b></div></div>
 <div class="n dim"><img src="{ic}"><div class="t"><div class="r"><span>BRINGYA</span><span>12:52</span></div><b>Your rider picked up your keys. Track them live.</b></div></div>
 <div class="n"><img src="{ic}"><div class="t"><div class="r"><span>BRINGYA</span><span>now</span></div><b>Delivered. PIN matched, photo saved. 🔑</b></div></div>
</div>

<div class="k sub">Keys, charger, laptop, documents. Picked up ASAP, same day across Edmonton.</div>
<div class="fine" style="justify-content:flex-end"><span style="font-weight:800;font-size:34px;color:{LIME}">From $9.99</span></div>"""
    return page(H, css, body)

# 4 ── Price: Swiss poster. One number, owned.
def price(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{BLUE};color:#fff}}
.from{{position:absolute;left:72px;top:{y0+(330 if tall else 240)}px;font-size:40px;font-weight:700;color:{LIME}}}
.big{{position:absolute;left:52px;top:{y0+(370 if tall else 270)}px;font-weight:900;font-size:390px;letter-spacing:-.075em;line-height:.9;color:#fff;white-space:nowrap}}
.big sup{{font-size:.42em;vertical-align:.95em;letter-spacing:-.02em;margin-right:6px}}
.rule{{position:absolute;left:72px;right:72px;top:{y0+(780 if tall else 680)}px;height:4px;background:rgba(255,255,255,.25)}}
.hh{{position:absolute;left:72px;top:{y0+(830 if tall else 730)}px;font-size:{100 if tall else 92}px;width:700px}}
.box{{position:absolute;right:30px;top:{y0+(860 if tall else 620)}px;width:330px;transform:rotate(10deg);filter:drop-shadow(0 40px 30px rgba(4,16,70,.45))}}
.list{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)+10}px;display:flex;gap:40px;font-size:27px;font-weight:700}}
.list span:before{{content:"";display:inline-block;width:14px;height:14px;border-radius:50%;background:{LIME};margin-right:12px;vertical-align:2px}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="from">Starting from</div>
<div class="big"><sup>$</sup>9.99</div>
<div class="rule"></div>
<div class="h hh">A parcel across Edmonton. Today.</div>
<img class="box" src="{A}/3d/package_3d.png">
<div class="list"><span>Price before you book</span><span>Live tracking</span><span>PIN handoff</span></div>"""
    return page(H, css, body)

# 5 ── Florist B2B: one giant button, the whole promise.
def ready(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{INK};color:#fff}}
.ph{{position:absolute;inset:0;width:100%;height:{1150 if tall else 900}px;object-fit:cover;object-position:50% 30%}}
.fade{{position:absolute;left:0;right:0;top:{(1150 if tall else 900)-640}px;height:640px;background:linear-gradient(180deg,rgba(6,16,46,0),{INK})}}
.topfade{{position:absolute;left:0;right:0;top:0;height:{480 if tall else 300}px;background:linear-gradient(180deg,rgba(6,16,46,.55),rgba(6,16,46,0))}}
.hh{{position:absolute;left:72px;top:{(1010 if tall else 680)}px;font-size:{104 if tall else 96}px}}
.btn{{position:absolute;left:72px;top:{(1270 if tall else 920)}px;display:flex;align-items:center;gap:26px}}
.b{{background:{LIME};color:{NAVY};font-weight:900;font-size:64px;letter-spacing:-.03em;padding:28px 70px;border-radius:999px;box-shadow:0 0 0 16px rgba(221,251,51,.16),0 0 0 34px rgba(221,251,51,.07)}}
.arrow{{font-size:30px;font-weight:600;color:rgba(255,255,255,.8);line-height:1.3}}
.sub{{position:absolute;left:72px;width:900px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.75)}}
.who{{position:absolute;left:72px;top:{y0+120}px;font-size:26px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:{LIME}}}
"""
    body = f"""<img class="ph" src="{A}/photos/florist-hands-bouquet-to-customer.jpg"><div class="topfade"></div><div class="fade"></div>
{logo(True)}<div class="url" style="color:#fff">bringya.ca/business</div>
<div class="h hh">You pack it.<br>We deliver it today.</div>
<div class="btn"><div class="b">Ready</div><div class="arrow">One tap and a<br>rider is on the way.</div></div>
<div class="k sub">Same-day delivery for Edmonton florists and gift shops. No monthly fee. Paid to your bank.</div>"""
    return page(H, css, body)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [("1-pin", pin), ("2-route", route), ("3-forgot", forgot), ("4-price", price), ("5-ready", ready)]:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-story.html").write_text(fn(1920))
    print("built")
