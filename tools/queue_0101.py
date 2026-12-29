"""Jan 1 2027 (New Year's Day). Rotation: 12:00 delivery customers, 18:00 Carpool Captains (coming soon)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
OUT = pathlib.Path(__file__).parent.parent / "build" / "2027-01-01"

def stores(H):
    """bold type + 3D."""
    tall = H > 1500
    y0 = 250 if tall else 64
    css = f"""
.c{{background:{LIME};color:{NAVY}}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.7}}
.hh{{position:absolute;left:72px;top:{y0+(200 if tall else 180)}px;font-size:{176 if tall else 150}px;letter-spacing:-.07em;line-height:.88}}
.hh em{{font-style:normal;color:{BLUE}}}
.st{{position:absolute;right:50px;top:{y0+(1020 if tall else 760)}px;width:{320 if tall else 250}px;transform:rotate(6deg);filter:drop-shadow(0 40px 30px rgba(10,22,64,.35))}}
.sub{{position:absolute;left:72px;width:{600 if tall else 560}px;top:{y0+(1080 if tall else 800)}px}}
"""
    body = f"""{logo(False)}<div class="url" style="color:{NAVY}">bringya.ca/business</div>
<div class="kick">Happy New Year</div>
<div class="h hh">Here's to<br>a local<br><em>2027.</em></div>
<img class="st" src="{A}/3d/department_store_3d.png">
<div class="k sub">Thank you to every Edmonton shop on BringYa. New here? List your shop and start the year with same-day orders.</div>"""
    return page(H, css, body)

def customers(H):
    """app UI: live tracking card."""
    tall = H > 1500
    y0 = 250 if tall else 64
    ct = 700 if tall else y0 + 500
    css = f"""
.c{{background:{BLUE};color:#fff}}
.kick{{position:absolute;left:72px;top:{y0+(150 if tall else 130)}px;font-size:28px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}}}
.hh{{position:absolute;left:72px;top:{y0+(200 if tall else 180)}px;font-size:{124 if tall else 110}px;letter-spacing:-.06em}}
.hh em{{font-style:normal;color:{LIME}}}
.card{{position:absolute;left:72px;right:72px;top:{ct}px;{'zoom:1.18;left:61px;right:61px;' if tall else ''}background:#fff;color:{NAVY};border-radius:40px;padding:44px 48px;box-shadow:0 50px 80px rgba(10,22,64,.35)}}
.lbl{{font-size:22px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;opacity:.5}}
.big{{font-weight:900;font-size:56px;letter-spacing:-.03em;margin-top:6px}}
.bar{{margin-top:30px;height:16px;border-radius:99px;background:#E6ECFF;overflow:hidden}}
.bar div{{width:72%;height:100%;background:{BLUE};border-radius:99px}}
.steps{{display:flex;justify-content:space-between;margin-top:14px;font-size:24px;font-weight:700;opacity:.6}}
.pin{{margin-top:34px;display:flex;align-items:center;justify-content:space-between;background:#F2F5FF;border-radius:24px;padding:24px 30px}}
.pin b{{font-size:28px}}
.pin span{{font-weight:900;font-size:44px;letter-spacing:.3em;color:{BLUE}}}
.tail{{position:absolute;left:72px;bottom:{(330 if tall else 64)+(110 if tall else 100)}px;font-weight:900;font-size:56px;letter-spacing:-.03em;color:{LIME}}}
.sub{{position:absolute;left:72px;width:900px;bottom:{(330 if tall else 64)+10}px;color:rgba(255,255,255,.88)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="kick">New Year's resolution</div>
<div class="h hh">Fewer errands.<br><em>More 2027.</em></div>
<div class="card"><div class="lbl">Your order</div><div class="big">On the way</div>
<div class="bar"><div></div></div><div class="steps"><span>Ready</span><span>Picked up</span><span>At your door</span></div>
<div class="pin"><b>PIN at the door</b><span>••••</span></div></div>
<div class="tail">From $9.99</div>
<div class="k sub">Groceries, gifts and parcels across Edmonton, same day and tracked live.</div>"""
    return page(H, css, body)

def carpool_captains(H):
    """app UI: post-a-trip form, no prices."""
    tall = H > 1500
    y0 = 250 if tall else 64
    ct = 600 if tall else y0 + 480
    css = f"""
.c{{background:{INK};color:#fff}}
.soon{{position:absolute;left:72px;top:{y0+120}px;background:{LIME};color:{NAVY};font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.hh{{position:absolute;left:72px;top:{y0+190}px;font-size:{124 if tall else 108}px;letter-spacing:-.06em}}
.hh em{{font-style:normal;color:{LIME}}}
.card{{position:absolute;left:72px;right:72px;top:{ct}px;{'zoom:1.18;left:61px;right:61px;' if tall else ''}background:#fff;color:{NAVY};border-radius:40px;padding:40px 48px;box-shadow:0 50px 80px rgba(0,0,0,.4)}}
.ttl{{font-weight:900;font-size:40px;letter-spacing:-.02em;margin-bottom:22px}}
.f{{display:flex;justify-content:space-between;align-items:center;border-top:3px solid #EEF1F8;padding:{22 if tall else 18}px 0}}
.f span{{font-size:22px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;opacity:.5}}
.f b{{font-size:36px;font-weight:800}}
.btn{{margin-top:22px;background:{BLUE};color:#fff;border-radius:22px;text-align:center;padding:24px;font-weight:800;font-size:34px}}
.disc{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)}px;font-size:{21 if tall else 19}px;line-height:1.4;color:rgba(255,255,255,.6)}}
"""
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="soon">Carpool · coming soon</div>
<div class="h hh">Heading back<br><em>on Sunday?</em></div>
<div class="card"><div class="ttl">Post a trip</div>
<div class="f"><span>From</span><b>Calgary</b></div>
<div class="f"><span>To</span><b>Edmonton</b></div>
<div class="f"><span>Leaving</span><b>Sun, 2 pm</b></div>
<div class="f"><span>Empty seats</span><b>3</b></div>
<div class="btn">Post trip</div></div>
<div class="disc">Offer your empty seats and share the fuel costs. BringYa Carpool is cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.</div>"""
    return page(H, css, body)

POSTS = [("1-stores-1000", stores), ("2-customers-1200", customers), ("3-riders-1800", carpool_captains)]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in POSTS:
        (OUT / f"{name}-feed.html").write_text(fn(1350))
        (OUT / f"{name}-tiktok.html").write_text(fn(1920))
    print("built")
