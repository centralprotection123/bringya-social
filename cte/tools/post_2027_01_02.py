"""Jan 2 (Edmonton): 09:00 pre-pour checks (photo with callouts), 18:00 trench backfill density (trench section)."""
import json, os, random, shutil
import samples_cte as S
def prepour():
    T=488; H=1350-170-T
    def lab(x,y,w,a,b,mx,my,side):
        lx=x+w/2; ly=y+(118 if side=="b" else 0)
        return f'''<svg width="1080" height="1350" style="position:absolute;left:0;top:0;z-index:2"><path d="M{lx} {ly}L{mx} {my}" stroke="#fff" stroke-width="6"/><rect x="{mx-15}" y="{my-15}" width="30" height="30" fill="{S.BLUE}" stroke="#fff" stroke-width="6"/></svg>
<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:118px;background:#fff;border-left:12px solid {S.BLUE};padding:14px 0 0 20px;z-index:3"><div data-qa="text" style="font-weight:800;font-size:36px;line-height:1.2;white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:600;font-size:31px;line-height:1.3;white-space:nowrap">{b}</div></div>'''
    return S.page("Pre-pour checks",f'''<div style="position:absolute;inset:0;background:{S.DEEP}"></div>
<div style="position:absolute;left:64px;top:224px"><h1 data-qa="text" style="color:#fff;font-size:100px;white-space:nowrap">Once it’s poured,<br><span style="color:{S.PALE}">it’s hidden.</span></h1></div>
<div class="ph" style="left:0;right:0;top:{T}px;height:{H}px;background-image:url({S.PH}cte-snow-machine.jpg);background-size:1350px auto;background-position:-172px -60px"></div>
{lab(64,T+44,330,"Surface","Ice and snow out?",140,T+262,"b")}{lab(686,T+44,330,"Rebar","Placed as drawn?",778,T+262,"b")}{lab(686,T+520,330,"Forms","Clean and set?",940,T+384,"t")}''',tagst=f"background:#fff;color:{S.INK}")
def trench():
    R=random.Random(8); G0,G1=520,1170; L,Rr=64,560; top=590; LH=104
    s=f'<rect x="0" y="{G0}" width="1080" height="{G1-G0}" fill="#6B5038"/>'
    for _ in range(900):
        x,y,r=R.uniform(0,1080),R.uniform(G0+6,G1),R.uniform(2,5)
        if x>Rr+20: continue
        s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{R.choice(["#5d4530","#7a5d43"])}"/>'
    s+=f'<rect x="{Rr+30}" y="{G0}" width="{1080-Rr-30}" height="{G1-G0}" fill="{S.INK}"/>'
    # open trench, bedding with pipe, then three packed layers
    s+=f'<rect x="{L}" y="{G0}" width="{Rr-L-34}" height="{1140-G0}" fill="{S.GREY}"/>'
    W=Rr-L-34; base=1140-170
    s+=f'<rect x="{L}" y="{base}" width="{W}" height="170" fill="#A9ADB1"/>'
    for _ in range(330):
        x,y,r=R.uniform(L+10,L+W-10),R.uniform(base+10,1130),R.uniform(5,10)
        s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{R.choice(["#8f9498","#c3c7ca","#9ba0a4"])}"/>'
    cx=L+W/2; s+=f'<circle cx="{cx}" cy="{base+88}" r="62" fill="{S.INK}"/><circle cx="{cx}" cy="{base+88}" r="45" fill="{S.GREY}"/>'
    lab=""
    for i,c in enumerate(["#8C6D4E","#7B5D40","#8C6D4E"]):
        y=base-LH*(i+1); s+=f'<rect x="{L}" y="{y}" width="{W}" height="{LH-6}" fill="{c}"/>'
        s+=f'<rect x="{L+W-86}" y="{y+22}" width="54" height="54" fill="{S.BLUE}"/><path d="M{L+W-74} {y+50}l11 11 20-24" fill="none" stroke="#fff" stroke-width="7"/>'
        lab+=f'<div data-qa="text" style="position:absolute;left:{L+28}px;top:{y+26}px;font-weight:800;font-size:36px;line-height:1.25;color:#fff;white-space:nowrap">Layer {i+1} tested</div>'
    lab+=f'<div data-qa="text" style="position:absolute;left:{L}px;width:{W}px;text-align:center;top:{base-3*LH-92}px;font-weight:700;font-size:34px;white-space:nowrap">Next layer goes here</div>'
    st=lambda n,a:f'<div style="display:flex;align-items:center;gap:24px;height:118px;border-top:3px solid rgba(255,255,255,.28)"><div data-qa="text" style="font-family:H;font-size:58px;color:{S.PALE};width:50px;line-height:1.2">{n}</div><div data-qa="text" style="font-weight:800;font-size:38px;color:#fff;white-space:nowrap">{a}</div></div>'
    return S.page("Compaction testing",f'''<div style="position:absolute;left:64px;top:222px"><h1 data-qa="text" style="font-size:94px;white-space:nowrap">Filling a trench?<br><span style="color:{S.BLUE}">Test as you go up.</span></h1></div>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0">{s}</svg>{lab}
<div style="position:absolute;left:634px;right:64px;top:610px">{st(1,"Place a layer")}{st(2,"Pack it")}{st(3,"Test density")}{st(4,"Add the next")}</div>''')
POSTS=[("2027-01-02/1-0900-pre-pour",prepour),("2027-01-02/2-1800-trench",trench)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
