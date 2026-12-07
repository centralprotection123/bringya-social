"""Lifestyle-style MuffinPOS post: real restaurant photo + REAL MuffinPOS screens on devices. 1080x1350 + QA."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from samples import BASE_CSS, A, QA_JS, NAVY, GREEN, GREEN_L, LIME
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ.get("MP_OUT", "/home/claude/work/lifestyle/")
os.makedirs(OUT, exist_ok=True)
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "photos") + "/"

ICON = {
 "table": '<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M3 9h18M6 9v10M18 9v10M9 9l-1-4h8l-1 4"/></svg>',
 "kds": '<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M7 8h4M7 11h6"/></svg>',
 "chart": '<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M5 19V11M12 19V6M19 19v-5"/></svg>',
 "offline": '<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M2 8.5a15 15 0 0 1 20 0M5.5 12a10 10 0 0 1 13 0M9 15.5a5 5 0 0 1 6 0"/><circle cx="12" cy="19" r="1.2" fill="#fff"/></svg>',
}


def post(bg_photo, bg_pos, headline, accent, tagline, icons, phone_img, phone_side="left"):
    icons_html = "".join(f'''<div style="display:flex;flex-direction:column;align-items:center;gap:8px;width:150px">
        <div style="width:78px;height:78px;border-radius:50%;border:3px solid {GREEN_L};background:rgba(11,30,64,.55);display:flex;align-items:center;justify-content:center">{ICON[k]}</div>
        <div data-qa="text" style="color:#fff;font-weight:600;font-size:24px;text-align:center;line-height:1.15;text-shadow:0 2px 8px rgba(0,0,0,.6)">{t}</div></div>''' for k, t in icons)
    css = BASE_CSS + f"""
    .photo {{ position:absolute; inset:0; background:url(file://{PH}{bg_photo}) {bg_pos}/cover no-repeat; }}
    .shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(8,20,44,.92) 0%, rgba(8,20,44,.78) 34%, rgba(8,20,44,.15) 58%, rgba(8,20,44,0) 70%, rgba(8,20,44,.35) 100%); }}
    .phone {{ background:#0E1116;border-radius:40px;padding:10px;box-shadow:0 30px 60px rgba(0,0,0,.55);position:absolute }}
    .phone img {{ display:block;width:100%;height:auto;border-radius:31px }}
    .stand {{ position:absolute; width:150px; height:120px; background:linear-gradient(#2A3038,#14181E); clip-path:polygon(38% 0,62% 0,70% 82%,100% 82%,100% 100%,0 100%,0 82%,30% 82%); }}
    """
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head>
    <body style="--H:1350px"><div class="photo"></div><div class="shade"></div>
    <div style="position:absolute;left:64px;top:64px;right:64px;display:flex;justify-content:space-between;align-items:center">
      <div class="logo" data-qa="mock"><img class="qa-img" src="file://{A}MuffinPOS_logo_full.png"></div>
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:26px;text-align:right;line-height:1.25">Desktop POS<br><span style="color:{LIME}">+ staff & owner app</span></div>
    </div>
    <div style="position:absolute;left:64px;right:64px;top:190px">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:78px;line-height:1.12;padding-bottom:16px">{headline}<br><span style="color:{GREEN_L}">{accent}</span></div>
      <div data-qa="text" style="color:#E6ECF5;font-weight:600;font-size:30px;margin-top:14px">{tagline}</div>
      <div style="display:flex;gap:10px;margin-top:30px">{icons_html}</div>
    </div>
    <div class="stand" style="left:{560 if phone_side=='left' else 400}px;top:1060px"></div>
    <div class="mon" data-qa="mock" style="position:absolute;left:{330 if phone_side=='left' else 150}px;top:690px;width:610px"><img class="qa-img" src="file://{A}Screenshot_desktop_POS.png"></div>
    <div class="phone" data-qa="mock" style="{'left:70px' if phone_side=='left' else 'right:70px'};top:715px;width:205px"><img class="qa-img" src="file://{A}{phone_img}"></div>
    <div style="position:absolute;left:48px;right:48px;bottom:64px;height:100px;background:{NAVY};border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:0 16px 0 32px;border:2px solid rgba(60,205,120,.55)">
      <div data-qa="text" style="color:#fff;font-weight:700;font-size:30px;white-space:nowrap">30-day free trial · <span style="color:{LIME}">No card</span></div>
      <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:30px;padding:18px 30px;border-radius:22px;white-space:nowrap">muffinpos.com</div>
    </div></body></html>'''
    return html


POSTS = [("13_lifestyle_restaurant", lambda: post(
    "muffinpos-burger-soda-wooden-table.jpg", "62% 60%",
    "Run your restaurant", "smoother.", "Orders · Kitchen · Delivery · Live reports",
    [("table", "Tables &<br>waiters"), ("kds", "Kitchen<br>display"), ("chart", "Live<br>reports"), ("offline", "Works<br>offline")],
    "Screenshot_app_overview.png", "left"))]

if __name__ == "__main__":
    rep = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
            html = OUT + name + ".html"
            open(html, "w").write(fn())
            pg.goto("file://" + html); pg.wait_for_timeout(500)
            rep[name] = pg.evaluate(QA_JS, False)
            png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
            pg.screenshot(path=png)
            Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
            pg.close()
        b.close()
    print(json.dumps(rep, indent=1))
