"""Dec 21 10:00 Edmonton: Owners (all business types) – last week before Christmas, extra holiday staff.
Two zoom crops of the REAL companion-app 'Choose device role' screen (title + description, and the 4 role cards
Waiter / Kitchen / Delivery / Owner) + 3 numbered step cards."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("MP_OUT", "/home/claude/work/d1221/")
from batch2 import PHONE_CSS, bg, OUT
from samples import page, header, footer, A, QA_JS, NAVY, GREEN
from playwright.sync_api import sync_playwright
from PIL import Image

INDIGO = "#4338CA"
im = Image.open(A + "Screenshot_app_roles.png").convert("RGB")
im.crop((40, 780, 1000, 1910)).save(A + "crop_roles_list.png")
im.crop((40, 480, 1000, 760)).save(A + "crop_roles_title.png")


def p_roles():
    steps = [("1", "Pick a role", "Waiter, Kitchen, Delivery or Owner"),
             ("2", "Hand it over", "Ready for the holiday shift"),
             ("3", "Only you change it", "The owner keeps control")]
    s = "".join(
        f'''<div class="card" style="display:flex;align-items:center;gap:18px;padding:18px 22px">
        <div data-qa="text" style="width:52px;height:52px;border-radius:50%;background:{INDIGO};color:#fff;font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center;flex:none">{n}</div>
        <div><div data-qa="text" style="font-weight:700;font-size:30px;line-height:1.2">{a}</div>
        <div data-qa="text" style="font-size:22px;color:#4B5568;line-height:1.3">{b}</div></div></div>''' for n, a, b in steps)
    inner = PHONE_CSS + header("OWNERS", INDIGO) + f'''
    <h1 data-qa="text">Extra holiday staff?<span class="a">One tap. Right role.</span></h1>
    <div class="sub" data-qa="text">Set each device to its job in the MuffinPOS<br>staff app. Only the owner can change it.</div>
    <div class="visual" style="gap:30px">
      <div class="zoom" data-qa="mock" style="width:430px"><img class="qa-img" src="file://{A}crop_roles_list.png"></div>
      <div style="display:flex;flex-direction:column;gap:16px;width:490px">
        <div class="zoom" data-qa="mock" style="width:490px"><img class="qa-img" src="file://{A}crop_roles_title.png"></div>
        {s}
      </div>
    </div>''' + footer()
    return page("feed", bg("#D6D3FF", "#C8F1DA", "#F1F0FF", "#FBFBFF"), INDIGO, inner)


if __name__ == "__main__":
    name = "35_owners_holiday_staff_roles"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        html = OUT + name + ".html"; open(html, "w").write(p_roles())
        pg.goto("file://" + html); pg.wait_for_timeout(400)
        errs = pg.evaluate(QA_JS, False)
        png = OUT + f"MuffinPOS_{name}_feed_1080x1350.png"
        pg.screenshot(path=png)
        Image.open(png).convert("RGB").save(png.replace(".png", ".jpg"), quality=92); os.remove(png)
        b.close()
    print(json.dumps(errs))
