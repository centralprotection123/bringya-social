"""Reusable BringYa post templates (feed 1080x1350 and TikTok 1080x1920).

Templates:
  photo_hero  - real photo on top, headline over a colour fade, info card below
  bold        - colour field, huge headline, info card, floating 3D objects
  phone       - headline + real app screen in a tilted phone + callout chips
Each returns full HTML. Paths are relative to posts/<date>/.
"""
A = "../../brand"
BADGES = ('<div class="stores"><span class="sb"><small>Download on the</small>App Store</span>'
          '<span class="sb"><small>Get it on</small>Google Play</span></div>')
NAVY, BLUE, LIME, LIGHT = "#0B1B4D", "#154CFE", "#DCFC33", "#F4F7FF"
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:%(H)dpx;overflow:hidden}
body{font-family:"DM Sans",sans-serif;-webkit-font-smoothing:antialiased}
.c{position:relative;width:1080px;height:%(H)dpx;overflow:hidden;background:var(--bg);color:var(--ink)}
.abs{position:absolute}
.photo{position:absolute;object-fit:cover}
.top{position:absolute;left:64px;right:%(R)dpx;top:%(T)dpx;display:flex;justify-content:space-between;align-items:center;z-index:5}
.logo{background:#fff;border-radius:22px;padding:16px 24px;box-shadow:0 10px 30px rgba(0,0,0,.2)}.logo img{width:210px;display:block}
.logo.bare{background:none;box-shadow:none;padding:0}.logo.bare img{width:230px}
.pill{font-weight:700;font-size:26px;padding:12px 22px;border-radius:999px;background:var(--pill);color:var(--pillink)}
h1{position:absolute;left:64px;font-weight:900;line-height:.98;letter-spacing:-.045em;z-index:4;color:var(--h1)}
.card{position:absolute;background:#fff;color:#0B1B4D;border-radius:28px;box-shadow:0 26px 50px rgba(0,0,0,.25);z-index:4}
.foot{position:absolute;left:0;right:0;bottom:0;height:calc(120px + %(FB)dpx);padding:0 %(R)dpx %(FB)dpx 64px;background:#0B1B4D;display:flex;align-items:center;justify-content:space-between;z-index:6}
.foot .url{color:#DDFB33;font-size:32px;font-weight:800}
.stores{display:flex;gap:12px}
.sb{display:flex;flex-direction:column;justify-content:center;background:#000;border:2px solid #A6A6A6;border-radius:14px;padding:6px 18px 8px;color:#fff;font-size:25px;font-weight:700;line-height:1.05;height:70px}
.sb small{font-size:14px;font-weight:500}
.step{display:flex;gap:16px;align-items:center}
.step i{flex:none;width:50px;height:50px;border-radius:50%%;background:#154CFE;color:#fff;font-style:normal;font-weight:800;font-size:23px;display:flex;align-items:center;justify-content:center}
.step b{display:block;font-size:28px;font-weight:800;letter-spacing:-.02em;line-height:1.1}
.step span{display:block;font-size:21px;color:#5B6890;font-weight:500}
.chip{position:absolute;z-index:5;background:#DDFB33;color:#0B1B4D;font-weight:800;font-size:27px;padding:14px 22px;border-radius:18px;box-shadow:0 16px 30px rgba(0,0,0,.22);display:flex;align-items:center;gap:10px;white-space:nowrap}
.chip i{width:30px;height:30px;border-radius:50%%;background:#0B1B4D;display:inline-flex;align-items:center;justify-content:center;flex:none}
.chip i:after{content:"";width:11px;height:6px;border-left:3px solid #DDFB33;border-bottom:3px solid #DDFB33;transform:rotate(-45deg) translate(1px,-1px)}
.o{position:absolute;filter:drop-shadow(0 20px 20px rgba(11,27,77,.35));z-index:3}
.phone{position:absolute;padding:14px;border-radius:58px;background:#0B1B4D;box-shadow:0 50px 80px rgba(5,18,70,.45),inset 0 0 0 3px #2A3B78;z-index:3}
.phone img{width:100%%;height:auto;display:block;border-radius:46px}
.sky{position:absolute;left:0;width:100%%;height:150px;opacity:.10}
"""
SKY = ('<svg class="sky" style="bottom:{b}px" viewBox="0 0 1080 220" preserveAspectRatio="none"><path fill="{c}" '
       'd="M0 220V150h40v-30h30v30h20V90h50v130h10V60h18v-22h8v22h18v160h20V110h40v110h16V130l30-30 30 30v90h20V70h60v150h12V150h40v-40h30v110h18V40h12V10h8v30h12v180h20V120h50v100h14V90h40v130h20V140h46v80h18V100h36v120h20V60h56v160h14V150h40v70h22V110h44v110h30V160h40v60z"/></svg>')

def _page(H, vars_, body):
    tall = H > 1500
    v = dict(H=H, R=140 if tall else 64, T=262 if tall else 56, FB=300 if tall else 0)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS % v}</style></head>'
            f'<body><div class="c" style="{vars_}">{body}</div></body></html>')

def _foot(url):
    return f'<div class="foot">{BADGES}<span class="url" data-qa="text">{url}</span></div>'

def steps_html(items, cols=1):
    """items: list of (marker, title, sub)."""
    s = "".join(f'<div class="step"><i>{m}</i><div><b>{t}</b><span>{d}</span></div></div>' for m, t, d in items)
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:22px 28px">{s}</div>'

def photo_hero(H, photo, pos, bg, pill, headline, card, url, h1size=88, light_card=True):
    tall = H > 1500
    ph = 1080 if tall else 940
    h1t = 820 if tall else 690
    ct = 1100 if tall else 960
    w = 876 if tall else 952
    fade = f"rgba(0,0,0,0)"
    return _page(H, f"--bg:{bg};--ink:#fff;--h1:#fff;--pill:{LIME};--pillink:{NAVY}", f"""
<img class="photo" src="{A}/photos/{photo}.jpg" style="left:0;top:0;width:1080px;height:{ph}px;object-position:{pos}">
<div class="abs" style="left:0;right:0;top:{ph-440}px;height:440px;background:linear-gradient(180deg,{bg}00,{bg}E6 78%,{bg})"></div>
<div class="abs" style="left:0;right:0;top:0;height:{420 if tall else 220}px;background:linear-gradient(180deg,rgba(11,27,77,.55),rgba(11,27,77,0))"></div>
<div class="top"><div class="logo"><img src="{A}/bringya-logo.png"></div><span class="pill" data-qa="text">{pill}</span></div>
<h1 data-qa="text" style="top:{h1t}px;font-size:{h1size}px;width:{w}px">{headline}</h1>
<div class="card" data-qa="text" style="left:64px;top:{ct}px;width:{w}px;padding:30px 32px">{card}</div>
{_foot(url)}""")

def bold(H, bg, ink, blob, pill, headline, card, url, objects, chip=None, h1size=112, card_w=560, sky=NAVY):
    """objects: list of (asset, x, y, w, rot) with y relative to the card top."""
    tall = H > 1500
    y0 = 262 if tall else 56
    h1t = y0 + 150
    nl = headline.count("<br>") + 1
    ct = h1t + int(h1size * 1.0 * nl) + (90 if tall else 70)
    card = card.replace('class="step"', 'class="step" style="padding:6px 0"')
    objs = "".join(f'<img class="o" src="{A}/3d/{a}_3d.png" style="left:{x}px;top:{ct+y}px;width:{w}px;transform:rotate({r}deg)">'
                   for a, x, y, w, r in objects)
    pillcol = f"--pill:{NAVY};--pillink:{LIME}" if bg == LIME else f"--pill:{LIME};--pillink:{NAVY}"
    logo = f'<div class="logo bare"><img src="{A}/bringya-logo.png"></div>' if bg in (LIME, LIGHT) else f'<div class="logo"><img src="{A}/bringya-logo.png"></div>'
    chip_html = ""
    if chip:
        chip_html = f'<div class="chip" data-qa="text" style="left:64px;top:{ct + chip[1]}px;{chip[2]}">{chip[0]}</div>'
    return _page(H, f"--bg:{bg};--ink:{ink};--h1:{ink};{pillcol}", f"""
<div class="abs" style="right:-220px;top:{ct-20}px;width:840px;height:840px;border-radius:50%;background:{blob}"></div>
{SKY.format(b=(300 if tall else 0)+120, c=sky)}
<div class="top">{logo}<span class="pill" data-qa="text">{pill}</span></div>
<h1 data-qa="text" style="top:{h1t}px;font-size:{h1size}px;width:{876 if tall else 952}px">{headline}</h1>
<div class="card" data-qa="text" style="left:64px;top:{ct}px;width:{card_w}px;padding:30px 32px">{card}</div>
{objs}{chip_html}
{_foot(url)}""")

def phone(H, bg, ink, blob, pill, headline, screen, chips, url, h1size=88, objects=()):
    """chips: list of text; placed left of the phone."""
    tall = H > 1500
    y0 = 262 if tall else 56
    h1t = y0 + 150
    nl = headline.count("<br>") + 1
    top = h1t + int(h1size * nl) + 50
    pw = 350 if not tall else 400
    chips_html = "".join(f'<div class="chip" data-qa="text" style="left:64px;top:{top + 40 + i*96}px"><i></i>{t}</div>' for i, t in enumerate(chips))
    objs = "".join(f'<img class="o" src="{A}/3d/{a}_3d.png" style="left:{x}px;top:{top+y}px;width:{w}px;transform:rotate({r}deg)">' for a, x, y, w, r in objects)
    pillcol = f"--pill:{NAVY};--pillink:{LIME}" if bg == LIME else f"--pill:{LIME};--pillink:{NAVY}"
    logo = f'<div class="logo bare"><img src="{A}/bringya-logo.png"></div>' if bg in (LIME, LIGHT) else f'<div class="logo"><img src="{A}/bringya-logo.png"></div>'
    return _page(H, f"--bg:{bg};--ink:{ink};--h1:{ink};{pillcol}", f"""
<div class="abs" style="right:-200px;top:{top-60}px;width:800px;height:800px;border-radius:50%;background:{blob}"></div>
<div class="top">{logo}<span class="pill" data-qa="text">{pill}</span></div>
<h1 data-qa="text" style="top:{h1t}px;font-size:{h1size}px;width:{876 if tall else 952}px">{headline}</h1>
<div class="phone" data-qa="mock" style="left:{1080-(140 if tall else 64)-pw}px;top:{top}px;width:{pw}px;transform:rotate(6deg)"><img src="{A}/screens/{screen}.png"></div>
{chips_html}{objs}
{_foot(url)}""")
