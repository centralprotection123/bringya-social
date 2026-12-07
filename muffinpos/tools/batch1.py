"""MuffinPOS batch 1 extra posts (feed 1080x1350), same design system + QA as samples.py."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from samples import page, header, footer, A, QA_JS, NAVY, GREEN, LIME
from qr import render as qr_render
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.environ.get("MP_OUT", "/home/claude/work/batch1/")
os.makedirs(OUT, exist_ok=True)
qr_render("https://muffinpos.com", module=16, quiet=2).save(A + "qr_muffinpos.png")


def p_qr_menu(size="feed"):
    feats = "".join(f'''<div style="display:flex;align-items:center;gap:16px;margin-top:22px"><div class="chk"></div>
        <div data-qa="text" style="font-weight:600;font-size:31px;line-height:1.2">{t}</div></div>'''
        for t in ["Made from your POS menu", "Customised to your brand", "Opens in any phone camera", "No app for guests"])
    inner = header("NEW · QR MENU", "#D97706") + f'''
    <h1 data-qa="text">Paper menus? Gone.<span class="a">Just scan.</span></h1>
    <div class="sub" data-qa="text">Put your MuffinPOS menu on every table.<br>Guests point their camera and browse.</div>
    <div class="visual" style="gap:44px">
      <div class="card" style="width:380px;overflow:hidden">
        <div data-qa="text" style="background:{GREEN};color:#fff;font-weight:700;font-size:32px;text-align:center;padding:22px 0;letter-spacing:1px">SCAN FOR MENU</div>
        <div style="padding:28px 40px 30px"><img class="qa-img" data-qa="mock" src="file://{A}qr_muffinpos.png" style="width:100%;height:auto;display:block">
        <div data-qa="text" style="font-weight:700;font-size:30px;text-align:center;margin-top:16px">Table 12</div></div>
      </div>
      <div style="flex:1">{feats}</div>
    </div>''' + footer()
    bg = "radial-gradient(circle at 88% 6%, #FFE2A8 0, transparent 42%), radial-gradient(circle at 4% 90%, #C8F1DA 0, transparent 40%), linear-gradient(#FFF6E3, #FFFCF5)"
    return page(size, bg, "#B45309", inner)


def p_repair_ticket(size="feed"):
    lines = [("Screen replacement", "Custom labour line", "Labour"), ("Replacement screen", "Scanned by barcode", "Part"),
             ("Phone case", "Added at checkout", "Add-on")]
    rows = "".join(f'''<div style="display:flex;justify-content:space-between;align-items:center;padding:14px 0;border-bottom:2px dashed #DDE3EC">
        <div><div data-qa="text" style="font-weight:600;font-size:31px">{a}</div>
        <div data-qa="text" style="font-size:24px;color:#4B5568">{b}</div></div>
        <div data-qa="text" style="font-weight:700;font-size:26px;color:#1D4ED8;background:#E8F0FF;padding:6px 16px;border-radius:12px">{c}</div></div>''' for a, b, c in lines)
    inner = header("MOBILE SHOPS", "#2563EB") + f'''
    <h1 data-qa="text">Fix it, sell the case.<span class="a">One ticket.</span></h1>
    <div class="sub" data-qa="text">Ring up repair labour, parts and add-ons<br>together, with the IMEI on the sale.</div>
    <div class="visual">
      <div class="card" style="width:780px;padding:30px 44px 34px">
        <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:3px solid {NAVY}">
          <div data-qa="text" style="font-weight:700;font-size:32px">REPAIR TICKET</div>
          <div data-qa="text" style="font-weight:700;font-size:26px;color:#fff;background:#2563EB;padding:8px 18px;border-radius:14px">IMEI captured ✓</div></div>
        {rows}
        <div style="display:flex;justify-content:space-between;padding-top:16px">
          <div data-qa="text" style="font-weight:700;font-size:34px">One sale</div>
          <div data-qa="text" style="font-weight:700;font-size:34px;color:{GREEN}">Ready to charge ✓</div></div>
      </div>
    </div>''' + footer()
    bg = "radial-gradient(circle at 90% 6%, #C9DCFF 0, transparent 42%), radial-gradient(circle at 0% 90%, #D4F3E2 0, transparent 40%), linear-gradient(#EEF4FF, #FBFCFF)"
    return page(size, bg, "#1D4ED8", inner)


def p_storefront(size="feed"):
    tiles = "".join(f'''<div style="background:#fff;border:2px solid #E6E6EE;border-radius:14px;padding:12px;flex:1">
        <div style="height:92px;border-radius:10px;background:#EDE9FE"></div>
        <div style="height:14px;width:80%;border-radius:7px;background:#D2D6E0;margin-top:14px"></div>
        <div style="height:14px;width:50%;border-radius:7px;background:#C4B5FD;margin-top:10px"></div>
        <div style="height:30px;border-radius:12px;background:#7C3AED;margin-top:14px"></div></div>''' for _ in range(3))
    chips = "".join(f'''<div style="display:flex;align-items:center;gap:12px;background:#fff;border-radius:40px;padding:14px 22px;box-shadow:0 8px 20px rgba(11,30,64,.10)">
        <div class="chk" style="width:34px;height:34px"></div><div data-qa="text" style="font-weight:600;font-size:30px;white-space:nowrap">{t}</div></div>'''
        for t in ["Own domain", "Pickup & delivery", "Shared stock"])
    inner = header("E-COMMERCE", "#7C3AED") + f'''
    <h1 data-qa="text">Your brand, online.<span class="a">Your own domain.</span></h1>
    <div class="sub" data-qa="text">A branded online store that shares one<br>catalogue and inventory with your POS.</div>
    <div class="visual" style="flex-direction:column;gap:30px">
      <div class="mon" data-qa="mock" style="width:760px;padding-top:50px">
        <div style="position:absolute;top:10px;left:50%;transform:translateX(-50%);background:#2A3140;color:#C8D0DC;font-size:20px;font-weight:500;padding:4px 26px;border-radius:14px">yourbrand.com</div>
        <div style="background:#FAFAFC;border-radius:10px;overflow:hidden">
          <div style="background:#7C3AED;padding:26px 30px"><div style="color:#fff;font-weight:700;font-size:34px">Your Store</div>
          <div style="color:#E9DDFF;font-size:20px;font-weight:500">Order online · Pickup or delivery</div></div>
          <div style="display:flex;gap:16px;padding:22px">{tiles}</div></div>
      </div>
      <div style="display:flex;gap:16px;flex-wrap:wrap;justify-content:center">{chips}</div>
    </div>''' + footer()
    bg = "radial-gradient(circle at 88% 6%, #DCCBFF 0, transparent 42%), radial-gradient(circle at 4% 90%, #C9E6FF 0, transparent 40%), linear-gradient(#F4EEFF, #FCFAFF)"
    return page(size, bg, "#6D28D9", inner)


POSTS = [("05_restaurants_qr_menu", p_qr_menu), ("06_mobile_shop_repair", p_repair_ticket), ("07_ecommerce_storefront", p_storefront)]

if __name__ == "__main__":
    rep = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, fn in POSTS:
            pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
            html = OUT + name + ".html"
            open(html, "w").write(fn())
            pg.goto("file://" + html); pg.wait_for_timeout(300)
            rep[name] = pg.evaluate(QA_JS, False)
            png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
            pg.screenshot(path=png)
            Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
            pg.close()
        b.close()
    print(json.dumps(rep, indent=1))
