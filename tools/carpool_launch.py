"""BringYa Carpool 'coming soon' announcement: one post for Captains and passengers."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ads_v2 import page, logo, A, NAVY, BLUE, LIME, INK
OUT = pathlib.Path(__file__).parent.parent / "build" / "carpool-launch"

def post(H):
    tall = H > 1500
    y0 = 250 if tall else 64
    mt = y0 + (300 if tall else 250)          # map top
    mh = 600 if tall else 520                   # map height
    ct = mt + mh + (40 if tall else 20)         # cards top
    css = f"""
.c{{background:{INK};color:#fff}}
.glow{{left:-200px;top:{mt-150}px;width:1480px;height:900px;background:radial-gradient(closest-side,rgba(21,76,254,.55),rgba(21,76,254,0))}}
.soon{{position:absolute;left:72px;top:{y0+120}px;background:{LIME};color:{NAVY};font-weight:800;font-size:26px;letter-spacing:.12em;text-transform:uppercase;padding:12px 22px;border-radius:999px}}
.hh{{position:absolute;left:72px;top:{y0+190}px;font-size:{104 if tall else 92}px}}
.hh em{{font-style:normal;color:{LIME}}}
.map{{position:absolute;left:0;top:{mt + (60 if tall else 50)}px;width:1080px;height:{mh}px}}
.city{{position:absolute;font-weight:800;font-size:28px;letter-spacing:.12em;text-transform:uppercase}}
.car{{position:absolute;width:{230 if tall else 190}px;filter:drop-shadow(0 30px 24px rgba(0,0,0,.45))}}
.cards{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)+(110 if tall else 100)}px;display:grid;grid-template-columns:1fr 1fr;gap:24px}}
.cd{{background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.14);border-radius:32px;padding:{34 if tall else 28}px}}
.cd .w{{font-size:22px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:{LIME}}}
.cd b{{display:block;font-size:{40 if tall else 36}px;font-weight:800;letter-spacing:-.02em;line-height:1.12;margin-top:12px}}
.cd p{{font-size:{25 if tall else 23}px;font-weight:500;line-height:1.4;color:rgba(255,255,255,.75);margin-top:12px}}
.disc{{position:absolute;left:72px;right:72px;bottom:{(330 if tall else 64)}px;font-size:{21 if tall else 19}px;line-height:1.4;color:rgba(255,255,255,.55)}}
"""
    if tall:
        body_top = mt + (60 if tall else 50)
    else:
        body_top = mt + 50
    w = 1080
    # route path in map coords
    path = f"M150 {mh-110} C 380 {mh-110}, 420 {mh*.35}, 640 {mh*.4} S 860 {mh*.2}, 930 {mh*.14}"
    body = f"""{logo(True)}<div class="url" style="color:{LIME}">bringya.ca</div>
<div class="abs glow"></div>
<div class="soon">Coming soon</div>
<div class="h hh">Going to Calgary?<br><em>Share the trip.</em></div>
<svg class="map" viewBox="0 0 {w} {mh}">
 <path d="M-20 {mh*.72} C 200 {mh*.6}, 340 {mh*.9}, 560 {mh*.7} S 900 {mh*.45}, 1100 {mh*.55}" stroke="{BLUE}" stroke-opacity=".35" stroke-width="40" fill="none" stroke-linecap="round"/>
 <path d="{path}" stroke="{LIME}" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="2 30"/>
 <circle cx="150" cy="{mh-110}" r="24" fill="{LIME}"/><circle cx="150" cy="{mh-110}" r="9" fill="{INK}"/>
 <circle cx="930" cy="{mh*.14}" r="34" fill="{LIME}"/><circle cx="930" cy="{mh*.14}" r="13" fill="{INK}"/>
</svg>
<div class="city" style="left:96px;top:{body_top+mh-80}px">Edmonton</div>
<div class="city" style="right:200px;top:{body_top+int(mh*.14)-18}px">Calgary</div>
<img class="car" src="{A}/3d/automobile_3d.png" style="left:470px;top:{body_top+int(mh*.4)-(150 if tall else 125)}px">
<div class="cards">
 <div class="cd"><div class="w">For Captains</div><b>Driving there anyway?</b><p>Offer your empty seats and share the fuel costs.</p></div>
 <div class="cd"><div class="w">For passengers</div><b>Need a seat?</b><p>Find a seat on a trip, or post a request.</p></div>
</div>
<div class="disc">BringYa Carpool: shared trips between cities, in the BringYa app. Cost-sharing between people already making the trip. It is not a taxi or ride-hailing service.</div>"""
    return page(H, css, body)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "carpool-soon-feed.html").write_text(post(1350))
    (OUT / "carpool-soon-tiktok.html").write_text(post(1920))
    print("built")
