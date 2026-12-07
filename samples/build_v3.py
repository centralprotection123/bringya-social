"""v3 samples: campaign style + human illustrations + infographics."""
import pathlib, re
D = pathlib.Path(__file__).parent
PEOPLE = D.parent / "brand" / "people"

def person(name, w, h):
    s = (PEOPLE / f"{name}.svg").read_text()
    s = re.sub(r'<svg ', f'<svg style="width:{w}px;height:{h}px" preserveAspectRatio="xMidYMax meet" ', s, count=1)
    s = re.sub(r'\swidth="[^"]*"', '', s, count=1)
    s = re.sub(r'\sheight="[^"]*"', '', s, count=1)
    return s

SKY = '<svg class="sky" viewBox="0 0 1080 220" preserveAspectRatio="none"><path d="M0 220V150h40v-30h30v30h20V90h50v130h10V60h18v-22h8v22h18v160h20V110h40v110h16V130l30-30 30 30v90h20V70h60v150h12V150h40v-40h30v110h18V40h12V10h8v30h12v180h20V120h50v100h14V90h40v130h20V140h46v80h18V100h36v120h20V60h56v160h14V150h40v70h22V110h44v110h30V160h40v60z"/></svg>'
BADGES = '<div class="stores"><span class="sb"><small>Download on the</small>App Store</span><span class="sb"><small>Get it on</small>Google Play</span></div>'

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;background:var(--bg);color:var(--ink)}
.c{position:relative;width:1080px;height:1350px;overflow:hidden}
.blob{position:absolute;border-radius:50%;background:var(--blob)}
.sky{position:absolute;left:0;bottom:120px;width:1080px;height:150px;opacity:.10}
.sky path{fill:var(--skyc)}
.top{position:absolute;left:64px;top:64px;right:64px;display:flex;justify-content:space-between;align-items:center}
.logo img{width:230px;display:block}
.logo.b{background:#fff;border-radius:22px;padding:16px 24px}.logo.b img{width:210px}
.pill{font-weight:700;font-size:26px;background:var(--pill);color:var(--pillink);padding:12px 22px;border-radius:999px}
h1{position:absolute;left:64px;top:196px;font-weight:900;font-size:96px;line-height:.98;letter-spacing:-.045em}
.card{position:absolute;background:#fff;color:#0B1B4D;border-radius:30px;box-shadow:0 30px 60px rgba(5,18,70,.28)}
.o{position:absolute;filter:drop-shadow(0 20px 20px rgba(11,27,77,.35))}
.ppl{position:absolute}
.foot{position:absolute;left:0;right:0;bottom:0;height:120px;background:#0B1B4D;display:flex;align-items:center;justify-content:space-between;padding:0 64px}
.foot .url{color:#DDFB33;font-size:34px;font-weight:800}
.stores{display:flex;gap:12px}
.sb{display:flex;flex-direction:column;justify-content:center;background:#000;border:2px solid #A6A6A6;border-radius:14px;padding:6px 20px 8px;color:#fff;font-size:27px;font-weight:700;line-height:1.05;height:72px}
.sb small{font-size:15px;font-weight:500}
/* steps infographic */
.steps{padding:30px 32px}
.steps h4{font-size:24px;font-weight:700;color:#5B6890;margin-bottom:14px}
.st{display:flex;gap:18px;align-items:flex-start;position:relative;padding-bottom:22px}
.st:last-child{padding-bottom:0}
.st:not(:last-child):after{content:"";position:absolute;left:25px;top:54px;bottom:2px;border-left:3px dashed #C9D4F7}
.st i{flex:none;width:52px;height:52px;border-radius:50%;background:#154CFE;color:#fff;font-style:normal;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center}
.st b{display:block;font-size:30px;font-weight:800;letter-spacing:-.02em;line-height:1.15}
.st span{display:block;font-size:22px;color:#5B6890;font-weight:500}
.chk{display:flex;flex-direction:column;gap:16px}
.chk div{font-size:30px;font-weight:700;display:flex;align-items:center;gap:14px}
.chk i{width:40px;height:40px;border-radius:12px;background:var(--chk);display:inline-flex;align-items:center;justify-content:center}
.chk i:after{content:"";width:14px;height:8px;border-left:4px solid var(--chkink);border-bottom:4px solid var(--chkink);transform:rotate(-45deg) translate(1px,-2px)}
"""

def page(vars_, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{{vars_}}}</style></head><body><div class="c">{body}</div></body></html>'

# ---------------- Customers ----------------
cust = page("--bg:#DDFB33;--ink:#0B1B4D;--blob:#154CFE;--skyc:#0B1B4D;--pill:#0B1B4D;--pillink:#DDFB33;--primary-svg-color:#DDFB33", f"""
<div class="blob" style="right:-170px;top:330px;width:760px;height:760px"></div>
{SKY}
<div class="top"><div class="logo"><img src="../brand/bringya-logo.png"></div><span class="pill" data-qa="text">Across Edmonton</span></div>
<h1 data-qa="text" style="width:900px">At your door.<br>Today.</h1>
<div class="card" data-qa="text" style="left:64px;top:430px;width:400px;background:#0B1B4D;color:#fff;padding:26px 30px">
  <div style="font-size:24px;font-weight:600;color:#C9D4F7">Starting from</div>
  <div style="font-size:84px;font-weight:900;letter-spacing:-.03em;line-height:1.02;color:#DDFB33">$9.99</div>
  <div style="font-size:24px;font-weight:600">Same-day parcels, food & shopping</div></div>
<div class="card steps" data-qa="text" style="left:64px;top:690px;width:440px">
  <h4>How it works</h4>
  <div class="st"><i>1</i><div><b>Book in the app</b><span>See the price first</span></div></div>
  <div class="st"><i>2</i><div><b>Track it live</b><span>Share the link</span></div></div>
  <div class="st"><i>3</i><div><b>PIN handoff</b><span>No porch drops</span></div></div></div>
<div class="ppl" data-qa="mock" style="left:540px;top:400px">{person('order-delivered', 500, 600)}</div>
<img class="o" src="../brand/3d/package_3d.png" style="left:900px;top:350px;width:150px;transform:rotate(12deg)">
<img class="o" src="../brand/3d/shopping_bags_3d.png" style="left:560px;top:930px;width:140px;transform:rotate(-10deg)">
<img class="o" src="../brand/3d/pizza_3d.png" style="left:900px;top:960px;width:130px;transform:rotate(-12deg)">
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca</span></div>
""")

# ---------------- Stores ----------------
store = page("--bg:#154CFE;--ink:#fff;--blob:#DDFB33;--skyc:#fff;--pill:#DDFB33;--pillink:#0B1B4D;--chk:#DDFB33;--chkink:#0B1B4D;--primary-svg-color:#154CFE", f"""
<div class="blob" style="right:-220px;top:300px;width:820px;height:820px"></div>
{SKY}
<div class="top"><div class="logo b"><img src="../brand/bringya-logo.png"></div><span class="pill" data-qa="text">For Edmonton stores</span></div>
<h1 data-qa="text" style="width:900px;font-size:88px">Holiday rush?<br>We'll deliver it.</h1>
<div class="chk" data-qa="text" style="position:absolute;left:64px;top:430px">
  <div><i></i>List at your own price</div><div><i></i>No monthly fee</div><div><i></i>No vans or drivers needed</div><div><i></i>Paid to your bank</div></div>
<div class="card" data-qa="text" style="left:64px;top:760px;width:430px;padding:26px 28px">
  <div style="font-size:22px;font-weight:700;color:#154CFE">Your BringYa Shop</div>
  <div style="font-size:30px;font-weight:800;letter-spacing:-.02em;margin:4px 0 16px">Order packed?</div>
  <div style="background:#154CFE;color:#fff;border-radius:18px;text-align:center;padding:16px;font-size:30px;font-weight:800">Tap Ready
   <div style="font-size:19px;font-weight:600;color:#DDE6FF">A rider is sent only then</div></div></div>
<div class="ppl" data-qa="mock" style="left:520px;top:380px">{person('deliveries', 540, 620)}</div>
<img class="o" src="../brand/3d/department_store_3d.png" style="left:860px;top:300px;width:170px;transform:rotate(6deg)">
<img class="o" src="../brand/3d/money_bag_3d.png" style="left:560px;top:1000px;width:130px;transform:rotate(-10deg)">
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca/business</span></div>
""")

# ---------------- Riders ----------------
rider = page("--bg:#0B1B4D;--ink:#fff;--blob:#DDFB33;--skyc:#fff;--pill:#DDFB33;--pillink:#0B1B4D;--chk:#DDFB33;--chkink:#0B1B4D;--primary-svg-color:#154CFE", f"""
<div class="blob" style="right:-200px;top:330px;width:800px;height:800px"></div>
{SKY}
<div class="top"><div class="logo b"><img src="../brand/bringya-logo.png"></div><span class="pill" data-qa="text">Now welcoming riders</span></div>
<h1 data-qa="text" style="width:900px">Your hours.<br>Your call.</h1>
<div class="chk" data-qa="text" style="position:absolute;left:64px;top:430px">
  <div><i></i>Go online when you want</div><div><i></i>See the payout first</div><div><i></i>Promos never cut your pay</div><div><i></i>Tips go mostly to you</div></div>
<div class="card" data-qa="text" style="left:64px;top:760px;width:430px;padding:26px 28px">
  <div style="font-size:20px;font-weight:700;color:#154CFE">New job nearby</div>
  <div style="font-size:30px;font-weight:800;letter-spacing:-.02em;margin:4px 0 14px">Pickup in your area</div>
  <div style="background:#F4F7FF;border-radius:16px;padding:14px 18px;font-size:20px;color:#3C4A73;font-weight:600">Your payout<b style="display:block;font-size:26px;color:#0B1B4D">Shown before you accept</b></div>
  <div style="display:flex;gap:12px;margin-top:14px"><span style="flex:1;text-align:center;border-radius:14px;padding:14px;font-size:24px;font-weight:800;background:#EEF2FD;color:#3C4A73">Decline</span><span style="flex:1;text-align:center;border-radius:14px;padding:14px;font-size:24px;font-weight:800;background:#DDFB33;color:#0B1B4D">Accept</span></div></div>
<div class="ppl" data-qa="mock" style="left:500px;top:470px">{person('on-the-way', 580, 520)}</div>
<img class="o" src="../brand/3d/round_pushpin_3d.png" style="left:900px;top:380px;width:120px;transform:rotate(10deg)">
<img class="o" src="../brand/3d/package_3d.png" style="left:860px;top:1000px;width:150px;transform:rotate(-8deg)">
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca/become-a-rider</span></div>
""")

for n, h in [("customers", cust), ("stores", store), ("riders", rider)]:
    (D / f"v3-{n}-feed.html").write_text(h)
print("built")
