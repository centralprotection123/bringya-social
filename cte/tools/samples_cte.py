"""Central Testing & Engineering design system + 5 samples. 1080x1350 for Facebook, Instagram, LinkedIn, Google."""
import os, sys, json
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+"/../..")
sys.path.insert(0,ROOT+"/cps/tools")
from samples import QA_JS
OUT=os.environ.get("CTE_OUT",ROOT+"/cte/samples/"); os.makedirs(OUT,exist_ok=True)
LOGO=f"file://{ROOT}/cte/brand/cte-logo.png"; PH=f"file://{ROOT}/brand/photos/"
FH="/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf"
BLUE,DEEP,INK,PALE,GREY="#044FAA","#032F68","#23272C","#8FC4FF","#EEF1F4"
CSS=f"""
@font-face{{font-family:H;src:url("file://{FH}")}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter;color:{INK};position:relative;background:{GREY}}}
.ph{{position:absolute;background-size:cover}}
.logo{{position:absolute;left:64px;top:0;background:#fff;padding:62px 30px 26px;z-index:4}}
.logo img{{width:350px;height:auto;display:block}}
.tag{{position:absolute;right:64px;top:62px;background:{INK};color:#fff;font-weight:700;font-size:27px;padding:17px 24px;z-index:4;white-space:nowrap}}
.col{{position:absolute;left:64px;right:64px;bottom:222px;z-index:3}}
h1{{font-family:H;font-weight:400;letter-spacing:-2px;line-height:1.04;font-size:92px;padding-bottom:10px}}
.sub{{font-weight:500;font-size:34px;line-height:1.36}}
.ft{{position:absolute;left:0;right:0;bottom:0;height:180px;background:{BLUE};color:#fff;display:flex;justify-content:space-between;align-items:center;padding:0 64px 16px;z-index:4}}
.ft .p{{font-family:H;font-size:50px;letter-spacing:-.5px;white-space:nowrap}} .ft .u{{font-weight:700;font-size:33px;white-space:nowrap}}
"""
def page(tag,body,foot="",tagst=""):
    return f'''<!doctype html><meta charset="utf-8"><style>{CSS}</style><body>{body}
<div class="logo"><img data-qa="mock" class="qa-img" src="{LOGO}"></div><div class="tag" style="{tagst}" data-qa="text">{tag}</div>
<div class="ft" style="{foot}"><div class="p" data-qa="text">780-900-7472</div><div class="u" data-qa="text">centralengineering.ca</div></div></body>'''
def concrete():
    cell=lambda a,b,s:f'<div style="flex:{s};border-top:6px solid {BLUE};padding-top:16px"><div data-qa="text" style="font-weight:800;font-size:33px">{a}</div><div data-qa="text" style="font-weight:500;font-size:31px;line-height:1.3;margin-top:4px">{b}</div></div>'
    return page("Concrete testing",f'''<div class="ph" style="left:0;right:0;top:0;height:640px;background-image:url({PH}cenlabs-concrete-test.jpg);background-position:42% 50%"></div>
<div style="position:absolute;left:0;right:0;top:640px;bottom:0;background:#fff"></div>
<div class="col"><h1 data-qa="text">Below 5°C?<br><span style="color:{BLUE}">Test the pour.</span></h1>
<div class="sub" data-qa="text" style="margin:8px 0 26px">Cold can stop concrete from gaining strength.<br>Know your mix before it sets.</div>
<div style="display:flex;gap:32px">{cell("On site","Slump, air content, temperature",1.35)}{cell("In the lab","Cylinder strength",1)}</div></div>''')
def road():
    def band(top,h,bg,dots,name,test,c):
        return f'<div style="position:absolute;left:0;right:0;top:{top}px;height:{h}px;background:{bg};overflow:hidden">{dots}<div style="position:absolute;left:64px;right:64px;top:0;bottom:0;display:flex;justify-content:space-between;align-items:center;color:{c}"><div data-qa="text" style="font-family:H;font-size:46px;white-space:nowrap">{name}</div><div data-qa="text" style="font-weight:700;font-size:33px;line-height:1.25;text-align:right">{test}</div></div></div>'
    import random; R=random.Random(4)
    def stones(h,n,a,b,cols):
        s=""
        for _ in range(n):
            x,y,r=R.uniform(0,1080),R.uniform(0,h),R.uniform(a,b); k=R.randint(5,7)
            if abs(y-h/2)<(34 if x<460 else 52)+r and (50-r<x<440+r or x>695-r) and x<1030+r: continue  # keep stones clear of the words
            import math
            pts=" ".join(f"{x+r*R.uniform(.75,1.1)*math.cos(6.283*i/k):.0f},{y+r*.8*R.uniform(.75,1.1)*math.sin(6.283*i/k):.0f}" for i in range(k))
            s+=f'<polygon points="{pts}" fill="{R.choice(cols)}"/>'
        return f'<svg width="1080" height="{h}" style="position:absolute;left:0;top:0">{s}</svg>'
    return page("Roads and parking lots",f'''<div style="position:absolute;left:64px;top:258px"><h1 data-qa="text" style="font-size:88px">A road is only as<br>good as <span style="color:{BLUE}">what’s<br>under it.</span></h1></div>
<div style="position:absolute;left:0;right:0;top:596px;height:14px;background:repeating-linear-gradient(90deg,#F4C430 0 90px,transparent 90px 150px)"></div>'''
+band(610,150,"#2B2E32",stones(150,420,2,5,["#3b3f44","#44494f","#1f2225"]),"Asphalt","Density, thickness,<br>mix quality","#fff")
+band(760,190,"#A9ADB1",stones(190,330,9,20,["#8f9498","#c3c7ca","#b7bbbe","#9ba0a4"]),"Granular base","Density and<br>moisture",INK)
+band(950,230,"#8A6A4B",stones(230,500,2,6,["#7a5c40","#9a7a59","#6d5138"]),"Subgrade soil","Proctor test, then<br>compaction on site","#fff"))
def pile():
    li=lambda a,b:f'<div style="display:flex;border-top:2px solid rgba(255,255,255,.35);padding:17px 0;font-size:32px"><div data-qa="text" style="width:240px;font-weight:800;color:{PALE}">{a}</div><div data-qa="text" style="font-weight:600;color:#fff;white-space:nowrap">{b}</div></div>'
    return page("Pile testing",f'''<div class="ph" style="inset:0 0 170px 0;background-image:linear-gradient(180deg,rgba(20,24,30,0) 30%,rgba(20,24,30,.9) 60%,#14181E 78%),url({PH}cte-drill-auger-soil.jpg);background-size:cover,auto 960px;background-repeat:no-repeat;background-position:0 0,46% 0"></div>
<div class="col"><h1 data-qa="text" style="color:#fff">Every pile needs<br>a paper trail.</h1>
<div class="sub" data-qa="text" style="color:#fff;margin:8px 0 26px">We watch the install, test the concrete<br>and document what went in the ground.</div>
{li("Pile types","Cast-in-place, CFA, screw, helical")}{li("Tests","Integrity, dynamic, static load")}</div>''',tagst=f"background:#fff;color:{INK}")
def water():
    items=["pH","Iron","Hardness","Chlorides","Manganese","Tannins","Alkalinity","Dissolved solids"]
    rows="".join(f'<div style="display:flex;align-items:center;gap:20px;padding:24px 0;border-top:2px solid #D5DBE1"><svg width="34" height="34" viewBox="0 0 34 34" style="flex:none"><path d="M17 2C17 2 5 15 5 22a12 11 0 0 0 24 0C29 15 17 2 17 2Z" fill="{BLUE}"/></svg><div data-qa="text" style="font-weight:700;font-size:34px;white-space:nowrap">{i}</div></div>' for i in items)
    return page("Water testing",f'''<div style="position:absolute;inset:0;background:{DEEP}"></div>
<div style="position:absolute;left:64px;top:262px"><h1 data-qa="text" style="color:#fff;font-size:98px">Clear water can<br>still <span style="color:{PALE}">fail a test.</span></h1></div>
<div style="position:absolute;left:64px;right:64px;top:528px;background:#fff;padding:38px 40px 24px"><div data-qa="text" style="font-weight:800;font-size:36px;margin-bottom:20px">What we check for</div>
<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:44px">{rows}</div></div>
<div class="col" style="bottom:216px"><div class="sub" data-qa="text" style="color:#fff">We take the sample, run the tests and report back.</div></div>''',tagst=f"background:{PALE};color:{INK}")
def noise():
    return page("Noise assessment",f'''<div class="ph" style="left:500px;right:0;top:0;height:850px;background-image:url({PH}cenlabs-worker-earmuffs.jpg);background-size:600px auto;background-position:50% 100%"></div>
<div style="position:absolute;left:64px;top:330px"><h1 data-qa="text" style="font-size:80px">How<br>loud is<br>your<br><span style="color:{BLUE}">site?</span></h1></div>
<div style="position:absolute;left:0;right:0;top:850px;bottom:0;background:{INK}"></div>
<div style="position:absolute;left:64px;right:64px;top:850px;height:320px;display:flex;flex-direction:column;justify-content:center;z-index:3"><div data-qa="text" style="font-family:H;font-size:96px;line-height:1.15;color:{PALE};white-space:nowrap">82 dBA</div>
<div class="sub" data-qa="text" style="color:#fff;margin-top:8px">If daily noise exposure may pass this level,<br>Alberta employers must have it assessed.</div></div>''',tagst=f"background:#fff;color:{INK}")
SAMPLES=[("1_concrete",concrete),("2_road_layers",road),("3_piles",pile),("4_water",water),("5_noise",noise)]
def render(posts,out=OUT):
    rep={}
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n,fn in posts:
            pg=b.new_page(viewport={"width":1080,"height":1350}); h=f"/tmp/{n}.html"; open(h,"w").write(fn())
            pg.goto("file://"+h); pg.wait_for_timeout(400); rep[n]=pg.evaluate(QA_JS,False)
            pg.screenshot(path=f"{out}{n}.jpg",type="jpeg",quality=93); pg.close()
        b.close()
    return rep
if __name__=="__main__": print(json.dumps(render(SAMPLES),indent=1))
