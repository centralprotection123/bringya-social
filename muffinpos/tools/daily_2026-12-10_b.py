"""Dec 10 17:00 Edmonton: Owners / all business types – one staff app, every role (REAL roles screen)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1210/")
from batch2 import PHONE_CSS, phone, bg, OUT
from samples import page, header, footer, QA_JS, NAVY
from playwright.sync_api import sync_playwright
from PIL import Image

TEAL = "#0F766E"


def p_team_roles():
    items = [("Waiter", "Fire orders from the table"), ("Kitchen", "Start, ready and bump tickets"),
             ("Delivery", "Orders on the road"), ("Owner", "Live sales and reports")]
    rows = "".join(f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:18px 24px">
        <div class="chk"></div><div><div data-qa="text" style="font-weight:700;font-size:31px">{t}</div>
        <div data-qa="text" style="font-size:24px;color:#4B5568">{s}</div></div></div>''' for t, s in items)
    inner = PHONE_CSS + header("YOUR WHOLE TEAM", TEAL) + f'''
    <h1 data-qa="text">One staff app.<span class="a">Every role covered.</span></h1>
    <div class="sub" data-qa="text">Set each phone or tablet as Waiter, Kitchen,<br>Delivery or Owner. Only you can change it.</div>
    <div class="visual" style="gap:40px">
      {phone("Screenshot_app_roles.png", 250)}
      <div style="display:flex;flex-direction:column;gap:16px;width:500px">{rows}</div>
    </div>''' + footer()
    return page("feed", bg("#B4EDE3", "#FFE1BF", "#E8F8F5", "#FAFDFC"), TEAL, inner)


if __name__ == "__main__":
    name = "14_owners_team_roles"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_team_roles())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
