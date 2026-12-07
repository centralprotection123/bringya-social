"""Build the onboarding sample posts (3 audiences x 2 sizes) as HTML."""
import pathlib
OUT = pathlib.Path(__file__).parent
LOGO = "../brand/bringya-logo.png"

BASE = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(W)dpx;height:%(H)dpx;overflow:hidden}
body{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;background:var(--bg);color:var(--ink)}
.canvas{position:relative;width:%(W)dpx;height:%(H)dpx;display:flex;flex-direction:column;
  padding:%(PT)dpx %(PR)dpx %(PB)dpx 64px}
.top{display:flex;justify-content:space-between;align-items:center;height:96px;flex:none}
.badge{background:#fff;border-radius:22px;padding:18px 26px;display:flex;align-items:center;box-shadow:0 6px 18px rgba(11,27,77,.18)}
.badge img{width:%(LOGO)dpx;height:auto;display:block}
.logo-plain img{width:%(LOGO)dpx;height:auto;display:block}
.tag{font-weight:700;font-size:26px;letter-spacing:.01em;padding:12px 22px;border-radius:999px;background:var(--pill);color:var(--pillink)}
h1{text-wrap:balance;font-weight:800;font-size:%(H1)dpx;line-height:1.02;letter-spacing:-.035em;margin-top:%(GAP)dpx}
.sub{text-wrap:balance;font-size:%(SUB)dpx;line-height:1.3;font-weight:500;color:var(--soft);margin-top:24px;max-width:900px}
.stage{flex:1;display:flex;align-items:center;justify-content:center;min-height:0}
.foot{flex:none;display:flex;justify-content:space-between;align-items:center;border-top:2px solid var(--rule);padding-top:26px;height:%(FOOT)dpx}
.foot .cta{font-weight:700;font-size:32px}
.foot .url{font-weight:800;font-size:32px;color:var(--accent)}
"""

def page(W, H, css, body, title):
    tall = H > 1500
    v = dict(W=W, H=H, PT=262 if tall else 64, PB=300 if tall else 56, PR=140 if tall else 64,
             LOGO=200 if not tall else 220, H1=100 if tall else 92, SUB=36 if tall else 34,
             GAP=44 if tall else 36, FOOT=96)
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{title}</title>
<style>{BASE % v}{css}</style></head><body>{body}</body></html>"""

# ---------- 1. Customers: gift tag ----------
CUST_CSS = """
body{--bg:#154CFE;--ink:#fff;--soft:#DDE6FF;--rule:rgba(255,255,255,.28);--accent:#DDFB33;--pill:#DDFB33;--pillink:#0B1B4D}
.giftwrap{position:relative;width:560px;height:520px}
.string{position:absolute;left:0;top:0;width:100%;height:100%}
.gtag{position:absolute;left:70px;top:90px;width:470px;background:#fff;color:#0B1B4D;border-radius:26px;
  padding:58px 44px 40px 96px;transform:rotate(-6deg);box-shadow:0 30px 60px rgba(5,18,70,.35),0 4px 0 #E3E9FF}
.gtag:before{content:"";position:absolute;left:34px;top:50%;width:34px;height:34px;margin-top:-17px;border-radius:50%;
  background:#154CFE;box-shadow:inset 0 0 0 7px #C9D4F7}
.field{border-bottom:2px dashed #C9D4F7;padding:14px 0 12px}
.field:last-child{border:0}
.field small{display:block;font-size:20px;font-weight:700;color:#5B6890;letter-spacing:.08em}
.field b{display:block;font-size:40px;font-weight:800;letter-spacing:-.02em;line-height:1.15}
.field b.lime{display:inline-block;background:#DDFB33;padding:2px 12px;border-radius:10px;margin-top:4px}
.ribbon{position:absolute;right:-6px;top:-30px;width:150px;height:150px}
"""
def cust(W, H):
    tall = H > 1500
    scale = 1.05 if tall else 1.14
    body = f"""<div class="canvas">
 <div class="top"><div class="badge"><img src="{LOGO}" alt="BringYa"></div><span class="tag" data-qa="text">Holiday season</span></div>
 <h1 data-qa="text">Forgot a gift?<br>It still arrives today.</h1>
 <div class="stage"><div class="giftwrap" data-qa="text" style="transform:scale({scale})">
   <svg class="string" viewBox="0 0 560 520"><path d="M120 318 C 30 250, 40 70, 170 60 C 290 52, 300 190, 120 318" fill="none" stroke="#DDFB33" stroke-width="7" stroke-linecap="round"/></svg>
   <div class="gtag">
     <div class="field"><small>TO</small><b>Mom, across Edmonton</b></div>
     <div class="field"><small>FROM</small><b>Me, still at work</b></div>
     <div class="field"><small>ARRIVES</small><b class="lime">Today</b></div>
   </div>
 </div></div>
 <p class="sub" data-qa="text">Same-day delivery starting from $9.99, with a PIN on every handoff.</p>
 <div class="foot" style="margin-top:34px"><span class="cta" data-qa="text">Book in the BringYa app</span><span class="url" data-qa="text">bringya.ca</span></div>
</div>"""
    return page(W, H, CUST_CSS, body, "Customers")

# ---------- 2. Stores: receipt ----------
STORE_CSS = """
body{--bg:#F4F7FF;--ink:#0B1B4D;--soft:#3C4A73;--rule:#C9D4F7;--accent:#154CFE;--pill:#0B1B4D;--pillink:#DDFB33}
.receipt{width:640px;background:#fff;color:#0B1B4D;padding:44px 46px 58px;transform:rotate(2.2deg);position:relative;
  box-shadow:0 34px 60px rgba(11,27,77,.16),0 2px 0 #E3E9FF;font-family:Inter,sans-serif;font-variant-numeric:tabular-nums;
  -webkit-mask:conic-gradient(from -45deg at bottom,#0000,#000 1deg 89deg,#0000 90deg) 50%/28px 100%}
.rh{font-family:Inter,sans-serif;font-weight:800;font-size:34px;letter-spacing:-.02em}
.rs{font-size:22px;color:#5B6890;margin-top:6px;margin-bottom:10px;font-weight:500}
.line{display:flex;justify-content:space-between;gap:20px;font-size:27px;font-weight:500;padding:16px 0;border-bottom:2px dashed #D5DDF5}
.line span:last-child{font-weight:800;text-align:right}
.tot{display:flex;justify-content:space-between;align-items:center;margin-top:22px;font-family:Inter,sans-serif}
.tot span{font-size:26px;font-weight:600}
.tot b{font-size:30px;font-weight:800;background:#DDFB33;padding:6px 14px;border-radius:10px}
"""
def store(W, H):
    tall = H > 1500
    scale = 1.15 if tall else 1.0
    body = f"""<div class="canvas">
 <div class="top"><div class="logo-plain"><img src="{LOGO}" alt="BringYa"></div><span class="tag" data-qa="text">For local stores</span></div>
 <h1 data-qa="text">Holiday rush?<br>We'll deliver it.</h1>
 <div class="stage"><div class="receipt" data-qa="text" style="transform:rotate(2.2deg) scale({scale})">
   <div class="rh">Your BringYa Shop</div><div class="rs">Holiday order, ready for pickup</div>
   <div class="line"><span>Your price</span><span>You set it</span></div>
   <div class="line"><span>Monthly fee</span><span>$0</span></div>
   <div class="line"><span>Delivery</span><span>BringYa</span></div>
   <div class="line"><span>Rider arrives</span><span>When you tap Ready</span></div>
   <div class="line"><span>Cash handling</span><span>None, card only</span></div>
   <div class="tot"><span>Paid to</span><b>Your bank</b></div>
 </div></div>
 <p class="sub" data-qa="text">List your store across Edmonton. No vans, no drivers to hire.</p>
 <div class="foot" style="margin-top:34px"><span class="cta" data-qa="text">List your store</span><span class="url" data-qa="text">bringya.ca/business</span></div>
</div>"""
    return page(W, H, STORE_CSS, body, "Stores")

# ---------- 3. Riders: week planner ----------
RIDER_CSS = """
body{--bg:#0B1B4D;--ink:#fff;--soft:#C9D4F7;--rule:rgba(255,255,255,.22);--accent:#DDFB33;--pill:#DDFB33;--pillink:#0B1B4D}
.plan{width:760px;background:#fff;color:#0B1B4D;border-radius:30px;padding:36px 38px 40px;box-shadow:0 34px 70px rgba(0,0,0,.4)}
.ph{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:22px}
.ph b{font-size:36px;font-weight:800;letter-spacing:-.02em}
.ph span{font-size:22px;font-weight:600;color:#5B6890}
.grid{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}
.d{font-size:20px;font-weight:700;color:#5B6890;text-align:center;padding-bottom:6px}
.col{position:relative;height:340px;background:#F4F7FF;border-radius:14px}
.blk{position:absolute;left:6px;right:6px;border-radius:10px;background:#154CFE;color:#fff;font-size:17px;font-weight:700;
  display:flex;align-items:flex-start;justify-content:center;padding-top:8px}
.blk.l{background:#DDFB33;color:#0B1B4D}
.key{display:flex;gap:26px;margin-top:22px;font-size:22px;font-weight:600;color:#3C4A73}
.key i{display:inline-block;width:22px;height:22px;border-radius:6px;vertical-align:-4px;margin-right:8px}
"""
def rider(W, H):
    tall = H > 1500
    scale = 1.06 if tall else 1.0
    blocks = {0: [(56, 34, "l", "5pm")], 2: [(14, 28, "", "11am")], 3: [], 4: [(56, 34, "l", "5pm")],
              5: [(6, 46, "", "10am")], 6: [(30, 30, "", "1pm")], 1: []}
    days = "Mon Tue Wed Thu Fri Sat Sun".split()
    cols = "".join(f'<div class="d">{d}</div>' for d in days)
    cols += "".join('<div class="col">' + "".join(
        f'<div class="blk {c}" style="top:{t}%;height:{h}%">{lab}</div>' for t, h, c, lab in blocks[i]) + '</div>'
        for i in range(7))
    body = f"""<div class="canvas">
 <div class="top"><div class="badge"><img src="{LOGO}" alt="BringYa"></div><span class="tag" data-qa="text">Now welcoming riders</span></div>
 <h1 data-qa="text">Your hours.<br>Your call.</h1>
 <div class="stage"><div class="plan" data-qa="text" style="transform:scale({scale})">
   <div class="ph"><b>My week</b><span>Online when I choose</span></div>
   <div class="grid">{cols}</div>
   <div class="key"><span><i style="background:#154CFE"></i>Daytime</span><span><i style="background:#DDFB33"></i>Evenings</span><span><i style="background:#F4F7FF;box-shadow:inset 0 0 0 2px #C9D4F7"></i>Off</span></div>
 </div></div>
 <p class="sub" data-qa="text">See your payout before you accept. Tips go mostly to you.</p>
 <div class="foot" style="margin-top:34px"><span class="cta" data-qa="text">Ride with BringYa</span><span class="url" data-qa="text">bringya.ca/become-a-rider</span></div>
</div>"""
    return page(W, H, RIDER_CSS, body, "Riders")

for name, fn in [("customers", cust), ("stores", store), ("riders", rider)]:
    (OUT / f"{name}-feed.html").write_text(fn(1080, 1350))
    (OUT / f"{name}-tiktok.html").write_text(fn(1080, 1920))
print("built")
