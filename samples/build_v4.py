"""v4 samples: real photography + infographics, campaign style."""
import pathlib
D = pathlib.Path(__file__).parent
BADGES = '<div class="stores"><span class="sb"><small>Download on the</small>App Store</span><span class="sb"><small>Get it on</small>Google Play</span></div>'
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;color:#fff}
.c{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--bg)}
.photo{position:absolute;object-fit:cover}
.shade{position:absolute;left:0;right:0}
.top{position:absolute;left:64px;top:56px;right:64px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.logo{background:#fff;border-radius:22px;padding:16px 24px;box-shadow:0 10px 30px rgba(0,0,0,.25)}.logo img{width:210px;display:block}
.pill{font-weight:700;font-size:26px;background:#DDFB33;color:#0B1B4D;padding:12px 22px;border-radius:999px}
h1{position:absolute;left:64px;font-weight:900;line-height:.98;letter-spacing:-.045em;z-index:4}
.card{position:absolute;background:#fff;color:#0B1B4D;border-radius:28px;box-shadow:0 26px 50px rgba(0,0,0,.30);z-index:4}
.foot{position:absolute;left:0;right:0;bottom:0;height:120px;background:#0B1B4D;display:flex;align-items:center;justify-content:space-between;padding:0 64px;z-index:6}
.foot .url{color:#DDFB33;font-size:34px;font-weight:800}
.stores{display:flex;gap:12px}
.sb{display:flex;flex-direction:column;justify-content:center;background:#000;border:2px solid #A6A6A6;border-radius:14px;padding:6px 20px 8px;color:#fff;font-size:27px;font-weight:700;line-height:1.05;height:72px}
.sb small{font-size:15px;font-weight:500}
.step{display:flex;gap:14px;align-items:center}
.step i{flex:none;width:48px;height:48px;border-radius:50%;background:#154CFE;color:#fff;font-style:normal;font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center}
.step b{display:block;font-size:26px;font-weight:800;letter-spacing:-.02em;line-height:1.1}
.step span{display:block;font-size:19px;color:#5B6890;font-weight:500}
.chip{position:absolute;z-index:5;background:#DDFB33;color:#0B1B4D;font-weight:800;font-size:28px;padding:14px 22px;border-radius:18px;box-shadow:0 16px 30px rgba(0,0,0,.25);display:flex;align-items:center;gap:10px}
.chip i{width:30px;height:30px;border-radius:50%;background:#0B1B4D;display:inline-flex;align-items:center;justify-content:center}
.chip i:after{content:"";width:11px;height:6px;border-left:3px solid #DDFB33;border-bottom:3px solid #DDFB33;transform:rotate(-45deg) translate(1px,-1px)}
"""
def page(bg, body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c" style="--bg:{bg}">{body}</div></body></html>'

LOGO = '<div class="logo"><img src="../brand/bringya-logo.png"></div>'

cust = page("#0B1B4D", f"""
<img class="photo" src="../brand/photos/courier-hands-box-to-woman-at-door.jpg" style="left:0;top:0;width:1080px;height:860px;object-position:60% 40%">
<div class="shade" style="top:420px;height:440px;background:linear-gradient(180deg,rgba(11,27,77,0),rgba(11,27,77,.92) 75%,#0B1B4D)"></div>
<div class="top">{LOGO}<span class="pill" data-qa="text">Across Edmonton</span></div>
<h1 data-qa="text" style="top:610px;font-size:100px;width:950px">At your door.<br>Today.</h1>
<div class="card" data-qa="text" style="left:64px;top:860px;width:300px;height:310px;background:#DDFB33;padding:28px">
  <div style="font-size:24px;font-weight:700">Starting from</div>
  <div style="font-size:82px;font-weight:900;letter-spacing:-.03em;line-height:1.05">$9.99</div>
  <div style="font-size:23px;font-weight:600;line-height:1.25">Same-day parcels, food & shopping</div></div>
<div class="card" data-qa="text" style="left:392px;top:860px;width:624px;height:310px;padding:28px 32px;display:flex;flex-direction:column;justify-content:space-between">
  <div class="step"><i>1</i><div><b>Book in the app</b><span>See the price before you confirm</span></div></div>
  <div class="step"><i>2</i><div><b>Track it live</b><span>Share the link, no account needed</span></div></div>
  <div class="step"><i>3</i><div><b>PIN handoff</b><span>No porch drops</span></div></div></div>
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca</span></div>
""")

store = page("#154CFE", f"""
<img class="photo" src="../brand/photos/cafe-owners-open-sign.jpg" style="left:0;top:0;width:1080px;height:760px;object-position:50% 45%">
<div class="shade" style="top:380px;height:380px;background:linear-gradient(180deg,rgba(21,76,254,0),rgba(21,76,254,.9) 80%,#154CFE)"></div>
<div class="top">{LOGO}<span class="pill" data-qa="text">For Edmonton stores</span></div>
<h1 data-qa="text" style="top:600px;font-size:92px;width:960px">Holiday rush?<br>We'll deliver it.</h1>
<div class="card" data-qa="text" style="left:64px;top:850px;width:952px;height:320px;padding:30px 34px;display:grid;grid-template-columns:1fr 1fr;gap:22px 30px;align-content:center">
  <div class="step"><i>✓</i><div><b>List at your price</b><span>BringYa adds its commission on top</span></div></div>
  <div class="step"><i>✓</i><div><b>$0 monthly fee</b><span>No subscription</span></div></div>
  <div class="step"><i>✓</i><div><b>Tap Ready</b><span>A rider is sent only then</span></div></div>
  <div class="step"><i>✓</i><div><b>Paid to your bank</b><span>After delivery, card only</span></div></div></div>
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca/business</span></div>
""")

rider = page("#0B1B4D", f"""
<img class="photo" src="../brand/photos/winter-cyclist-holiday-street.jpg" style="left:0;top:0;width:1080px;height:1230px;object-position:50% 70%">
<div class="shade" style="top:0;height:520px;background:linear-gradient(180deg,rgba(11,27,77,.85),rgba(11,27,77,0))"></div>
<div class="shade" style="top:760px;height:470px;background:linear-gradient(180deg,rgba(11,27,77,0),rgba(11,27,77,.85))"></div>
<div class="top">{LOGO}<span class="pill" data-qa="text">Now welcoming riders</span></div>
<h1 data-qa="text" style="top:200px;font-size:104px;width:900px">Your hours.<br>Your call.</h1>
<div class="card" data-qa="text" style="left:64px;top:860px;width:470px;padding:26px 28px">
  <div style="font-size:20px;font-weight:700;color:#154CFE">New job nearby</div>
  <div style="font-size:30px;font-weight:800;letter-spacing:-.02em;margin:4px 0 14px">Pickup in your area</div>
  <div style="background:#F4F7FF;border-radius:16px;padding:14px 18px;font-size:20px;color:#3C4A73;font-weight:600">Your payout<b style="display:block;font-size:26px;color:#0B1B4D">Shown before you accept</b></div>
  <div style="display:flex;gap:12px;margin-top:14px"><span style="flex:1;text-align:center;border-radius:14px;padding:14px;font-size:24px;font-weight:800;background:#EEF2FD;color:#3C4A73">Decline</span><span style="flex:1;text-align:center;border-radius:14px;padding:14px;font-size:24px;font-weight:800;background:#DDFB33;color:#0B1B4D">Accept</span></div></div>
<div class="chip" data-qa="text" style="left:600px;top:900px"><i></i>Go online anytime</div>
<div class="chip" data-qa="text" style="left:600px;top:990px"><i></i>Tips go mostly to you</div>
<div class="chip" data-qa="text" style="left:600px;top:1080px;background:#fff"><i></i>Promos never cut your pay</div>
<div class="foot">{BADGES}<span class="url" data-qa="text">bringya.ca/become-a-rider</span></div>
""")
for n, h in [("customers", cust), ("stores", store), ("riders", rider)]:
    (D / f"v4-{n}-feed.html").write_text(h)
print("built")
