"""Posts for Mon 2026-12-07 (Edmonton). Each in feed 4:5 (1080x1350) and TikTok 9:16 (1080x1920)."""
import pathlib
D = pathlib.Path(__file__).parent
A = "../../brand"
BADGES = '<div class="stores"><span class="sb"><small>Download on the</small>App Store</span><span class="sb"><small>Get it on</small>Google Play</span></div>'
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(W)dpx;height:%(H)dpx;overflow:hidden}
body{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;color:#fff}
.c{position:relative;width:%(W)dpx;height:%(H)dpx;overflow:hidden;background:var(--bg)}
.abs{position:absolute}
.photo{position:absolute;object-fit:cover}
.top{position:absolute;left:64px;right:%(R)dpx;top:%(T)dpx;display:flex;justify-content:space-between;align-items:center;z-index:5}
.logo{background:#fff;border-radius:22px;padding:16px 24px;box-shadow:0 10px 30px rgba(0,0,0,.22)}.logo img{width:210px;display:block}
.pill{font-weight:700;font-size:26px;background:#DDFB33;color:#0B1B4D;padding:12px 22px;border-radius:999px}
h1{position:absolute;left:64px;font-weight:900;line-height:.98;letter-spacing:-.045em;z-index:4}
.card{position:absolute;background:#fff;color:#0B1B4D;border-radius:28px;box-shadow:0 26px 50px rgba(0,0,0,.28);z-index:4}
.foot{position:absolute;left:0;right:0;bottom:0;height:calc(120px + %(FB)dpx);padding-bottom:%(FB)dpx !important;background:#0B1B4D;display:flex;align-items:center;justify-content:space-between;padding:0 %(R)dpx 0 64px;z-index:6}
.foot .url{color:#DDFB33;font-size:32px;font-weight:800}
.stores{display:flex;gap:12px}
.sb{display:flex;flex-direction:column;justify-content:center;background:#000;border:2px solid #A6A6A6;border-radius:14px;padding:6px 18px 8px;color:#fff;font-size:25px;font-weight:700;line-height:1.05;height:70px}
.sb small{font-size:14px;font-weight:500}
.step{display:flex;gap:14px;align-items:center}
.step i{flex:none;width:48px;height:48px;border-radius:50%%;background:#154CFE;color:#fff;font-style:normal;font-weight:800;font-size:22px;display:flex;align-items:center;justify-content:center}
.step b{display:block;font-size:27px;font-weight:800;letter-spacing:-.02em;line-height:1.1}
.step span{display:block;font-size:20px;color:#5B6890;font-weight:500}
.chip{position:absolute;z-index:5;background:#DDFB33;color:#0B1B4D;font-weight:800;font-size:28px;padding:14px 22px;border-radius:18px;box-shadow:0 16px 30px rgba(0,0,0,.25);display:flex;align-items:center;gap:10px;white-space:nowrap}
.chip i{width:30px;height:30px;border-radius:50%%;background:#0B1B4D;display:inline-flex;align-items:center;justify-content:center}
.chip i:after{content:"";width:11px;height:6px;border-left:3px solid #DDFB33;border-bottom:3px solid #DDFB33;transform:rotate(-45deg) translate(1px,-1px)}
.o{position:absolute;filter:drop-shadow(0 20px 20px rgba(11,27,77,.35));z-index:3}
.sky{position:absolute;left:0;width:100%%;height:150px;opacity:.10}
"""
SKY = '<svg class="sky" style="bottom:{b}px" viewBox="0 0 1080 220" preserveAspectRatio="none"><path fill="{c}" d="M0 220V150h40v-30h30v30h20V90h50v130h10V60h18v-22h8v22h18v160h20V110h40v110h16V130l30-30 30 30v90h20V70h60v150h12V150h40v-40h30v110h18V40h12V10h8v30h12v180h20V120h50v100h14V90h40v130h20V140h46v80h18V100h36v120h20V60h56v160h14V150h40v70h22V110h44v110h30V160h40v60z"/></svg>'

def page(W, H, bg, body):
    tall = H > 1500
    v = dict(W=W, H=H, R=140 if tall else 64, T=262 if tall else 56, FB=300 if tall else 0)
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS % v}</style></head><body><div class="c" style="--bg:{bg}">{body}</div></body></html>'

LOGO = f'<div class="logo"><img src="{A}/bringya-logo.png"></div>'

# ---------- 1. STORES 10:00 : human photo + infographic ----------
def stores(W, H):
    tall = H > 1500
    if not tall:
        ph, h1t, cardt = 880, 640, 900
    else:
        ph, h1t, cardt = 1060, 820, 1100
    return page(W, H, "#154CFE", f"""
<img class="photo" src="{A}/photos/florist-hands-bouquet-to-customer.jpg" style="left:0;top:0;width:{W}px;height:{ph}px;object-position:55% 40%">
<div class="abs" style="left:0;right:0;top:{ph-420}px;height:420px;background:linear-gradient(180deg,rgba(21,76,254,0),rgba(21,76,254,.92) 78%,#154CFE)"></div>
<div class="abs" style="left:0;right:0;top:0;height:{'420' if tall else '200'}px;background:linear-gradient(180deg,rgba(11,27,77,.55),rgba(11,27,77,0))"></div>
<div class="top">{LOGO}<span class="pill" data-qa="text">For Edmonton shops</span></div>
<h1 data-qa="text" style="top:{h1t}px;font-size:{86 if not tall else 92}px;width:{900 if not tall else 860}px">Holiday orders?<br>We deliver them.</h1>
<div class="card" data-qa="text" style="left:64px;top:{cardt}px;width:{952 if not tall else 876}px;padding:30px 32px;display:grid;grid-template-columns:{'1fr 1fr' if not tall else '1fr'};gap:22px 28px">
  <div class="step"><i>✓</i><div><b>Sell at your price</b><span>We add our commission on top</span></div></div>
  <div class="step"><i>✓</i><div><b>$0 monthly fee</b><span>No subscription</span></div></div>
  <div class="step"><i>✓</i><div><b>Tap Ready</b><span>A rider is sent only then</span></div></div>
  <div class="step"><i>✓</i><div><b>Paid to your bank</b><span>After delivery, card only</span></div></div></div>
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca/business</span></div>
""")

# ---------- 2. CUSTOMERS 12:00 : bold type + 3D + PIN infographic ----------
def customers(W, H):
    tall = H > 1500
    y0 = 262 if tall else 56
    h1t = y0 + 150
    pin_t = h1t + (430 if tall else 330)
    return page(W, H, "#DDFB33", f"""
<div class="abs" style="right:-200px;top:{pin_t-120}px;width:820px;height:820px;border-radius:50%;background:#154CFE"></div>
{SKY.format(b=(300 if tall else 0)+120, c='#0B1B4D')}
<div class="top"><div class="logo" style="box-shadow:none;padding:0;background:none"><img src="{A}/bringya-logo.png" style="width:230px"></div><span class="pill" data-qa="text" style="background:#0B1B4D;color:#DDFB33">Holiday season</span></div>
<h1 data-qa="text" style="top:{h1t}px;color:#0B1B4D;font-size:{96 if not tall else 100}px;width:{940 if not tall else 860}px">Handed to you.<br>Not left on<br>the porch.</h1>
<div class="card" data-qa="text" style="left:{64 if not tall else 64}px;top:{pin_t}px;width:{560}px;padding:30px 34px">
  <div style="font-size:22px;font-weight:700;color:#154CFE">Your delivery PIN</div>
  <div style="display:flex;gap:14px;margin:14px 0 16px">{''.join(f'<span style="width:100px;height:116px;border-radius:20px;background:#F4F7FF;border:3px solid #154CFE;display:flex;align-items:center;justify-content:center;font-size:66px;font-weight:900;color:#0B1B4D">{d}</span>' for d in '4827')}</div>
  <div style="font-size:24px;font-weight:600;color:#3C4A73;line-height:1.3">Share it with your rider at the door. No PIN, no handoff.</div></div>
<img class="o" src="{A}/3d/locked_3d.png" style="left:{690 if not tall else 640}px;top:{pin_t-90}px;width:200px;transform:rotate(10deg)">
<img class="o" src="{A}/3d/package_3d.png" style="left:{720 if not tall else 650}px;top:{pin_t+200}px;width:240px;transform:rotate(-8deg)">
<img class="o" src="{A}/3d/wrapped_gift_3d.png" style="left:{600 if not tall else 560}px;top:{pin_t+380}px;width:150px;transform:rotate(8deg)">
<div class="chip" data-qa="text" style="left:64px;top:{pin_t+(400 if not tall else 420)}px;background:#0B1B4D;color:#fff"><i style="background:#DDFB33"></i>Same day, starting from $9.99</div>
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca</span></div>
""").replace('.chip i:after{', '.chip i:after{') .replace('border-left:3px solid #DDFB33;border-bottom:3px solid #DDFB33', 'border-left:3px solid #0B1B4D;border-bottom:3px solid #0B1B4D') if False else page(W, H, "#DDFB33", f"""
<div class="abs" style="right:-200px;top:{pin_t-120}px;width:820px;height:820px;border-radius:50%;background:#154CFE"></div>
{SKY.format(b=(300 if tall else 0)+120, c='#0B1B4D')}
<div class="top"><div class="logo" style="box-shadow:none;padding:0;background:none"><img src="{A}/bringya-logo.png" style="width:230px"></div><span class="pill" data-qa="text" style="background:#0B1B4D;color:#DDFB33">Holiday season</span></div>
<h1 data-qa="text" style="top:{h1t}px;color:#0B1B4D;font-size:{96 if not tall else 100}px;width:{940 if not tall else 860}px">Handed to you.<br>Not left on<br>the porch.</h1>
<div class="card" data-qa="text" style="left:64px;top:{pin_t}px;width:560px;padding:30px 34px">
  <div style="font-size:22px;font-weight:700;color:#154CFE">Your delivery PIN</div>
  <div style="display:flex;gap:14px;margin:14px 0 16px">{''.join(f'<span style="width:100px;height:116px;border-radius:20px;background:#F4F7FF;border:3px solid #154CFE;display:flex;align-items:center;justify-content:center;font-size:66px;font-weight:900;color:#0B1B4D">{d}</span>' for d in '4827')}</div>
  <div style="font-size:24px;font-weight:600;color:#3C4A73;line-height:1.3">Share it with your rider at the door. No PIN, no handoff.</div></div>
<img class="o" src="{A}/3d/locked_3d.png" style="left:{690 if not tall else 640}px;top:{pin_t-90}px;width:200px;transform:rotate(10deg)">
<img class="o" src="{A}/3d/package_3d.png" style="left:{720 if not tall else 650}px;top:{pin_t+200}px;width:240px;transform:rotate(-8deg)">
<img class="o" src="{A}/3d/wrapped_gift_3d.png" style="left:{600 if not tall else 560}px;top:{pin_t+380}px;width:150px;transform:rotate(8deg)">
<div class="chip" data-qa="text" style="left:64px;top:{pin_t+(400 if not tall else 420)}px;background:#0B1B4D;color:#fff">Same day, starting from <span style="color:#DDFB33">$9.99</span></div>
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca</span></div>
""")

# ---------- 3. RIDERS 18:00 : human photo + job card + chips ----------
def riders(W, H):
    tall = H > 1500
    foot_top = H - (300 if tall else 0) - 120
    return page(W, H, "#0B1B4D", f"""
<img class="photo" src="{A}/photos/delivery-woman-holding-packages.jpg" style="left:{0 if tall else 380}px;top:{600 if tall else 0}px;width:{W if tall else 700}px;height:{foot_top-(600 if tall else 0)}px;object-position:50% {8 if tall else 45}%;{'-webkit-mask-image:linear-gradient(180deg,transparent,#000 260px)' if tall else ''}">
<div class="abs" style="left:0;right:0;top:0;height:{"900" if tall else "560"}px;background:linear-gradient(180deg,rgba(11,27,77,1) 62%,rgba(11,27,77,0))"></div>
<div class="abs" style="left:0;right:0;top:{foot_top-520}px;height:520px;background:linear-gradient(180deg,rgba(11,27,77,0),rgba(11,27,77,.88))"></div>
{'' if tall else '<div class="abs" style="left:380px;top:0;width:360px;height:'+str(foot_top)+'px;background:linear-gradient(90deg,#0B1B4D,rgba(11,27,77,0))"></div>'}
<div class="top">{LOGO}<span class="pill" data-qa="text">Now welcoming riders</span></div>
<h1 data-qa="text" style="top:{(262 if tall else 56)+150}px;font-size:{96 if not tall else 100}px;width:{900 if not tall else 860}px">See your pay<br>before you ride.</h1>
<div class="card" data-qa="text" style="left:64px;top:{450 if not tall else foot_top-640}px;width:470px;padding:26px 28px">
  <div style="font-size:20px;font-weight:700;color:#154CFE">New job nearby</div>
  <div style="font-size:30px;font-weight:800;letter-spacing:-.02em;margin:4px 0 14px">Pickup in your area</div>
  <div style="background:#F4F7FF;border-radius:16px;padding:14px 18px;font-size:20px;color:#3C4A73;font-weight:600">Your payout<b style="display:block;font-size:26px;color:#0B1B4D">Shown before you accept</b></div>
  <div style="display:flex;gap:12px;margin-top:14px"><span style="flex:1;text-align:center;border-radius:14px;padding:14px;font-size:24px;font-weight:800;background:#EEF2FD;color:#3C4A73">Decline</span><span style="flex:1;text-align:center;border-radius:14px;padding:14px;font-size:24px;font-weight:800;background:#DDFB33;color:#0B1B4D">Accept</span></div></div>
{''.join(f'<div class="chip" data-qa="text" style="left:64px;top:{820+i*88}px;{bg}"><i></i>{t}</div>' for i,(t,bg) in enumerate([("Go online anytime",""),("Tips go mostly to you",""),("Promos never cut your pay","background:#fff")]) if not tall)}
{('<div class="chip" data-qa="text" style="left:64px;top:'+str(foot_top-140)+'px"><i></i>Go online anytime</div><div class="chip" data-qa="text" style="left:460px;top:'+str(foot_top-140)+'px;background:#fff"><i></i>Tips mostly yours</div>') if tall else ''}
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca/become-a-rider</span></div>
""")

for name, fn in [("1-stores-1000", stores), ("2-customers-1200", customers), ("3-riders-1800", riders)]:
    (D / f"{name}-feed.html").write_text(fn(1080, 1350))
    (D / f"{name}-tiktok.html").write_text(fn(1080, 1920))
print("built")
