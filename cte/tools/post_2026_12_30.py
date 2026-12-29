"""Dec 30 (Edmonton): 09:00 welding fume exposure (dark photo statement), 18:00 asphalt thickness/density/mix (cutaway parking lot drawing)."""
import json, os, random, shutil
import samples_cte as S
def fume():
    return S.page("Exposure assessment",f'''<div style="position:absolute;inset:0;background:#0D1014"></div>
<div class="ph" style="left:0;right:0;top:120px;height:810px;background-image:linear-gradient(180deg,#0D1014 0,rgba(13,16,20,0) 14%,rgba(13,16,20,0) 82%,#0D1014 100%),url({S.PH}cte-welder-e.jpg);background-size:cover,1080px auto;background-position:0 0"></div>
<div class="col" style="bottom:212px"><h1 data-qa="text" style="color:#fff;font-size:84px;white-space:nowrap">The hood stops the<br>flash. <span style="color:{S.PALE}">Not the fume.</span></h1>
<div class="sub" data-qa="text" style="color:#fff;margin-top:6px">Find out what your welders are breathing.</div></div>''',tagst=f"background:#fff;color:{S.INK}")
def asphalt():
    R=random.Random(5); T=640; L,Rt=770,694; B=872
    edge=lambda x:L+(Rt-L)*x/1080
    st=""
    for _ in range(900):
        x=R.uniform(0,1080); r=R.uniform(2,5); y=R.uniform(T+6,edge(x)-6)
        if 180<x<420 and T+30<y<T+100: continue
        st+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{R.choice(["#3d4248","#4a5057","#1c1f22"])}"/>'
    gr=""
    for _ in range(620):
        x=R.uniform(0,1080); r=R.uniform(6,13); y=R.uniform(edge(x)+4,B-14)
        gr+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r:.0f}" ry="{r*.7:.0f}" fill="{R.choice(["#8f9498","#c3c7ca","#b7bbbe","#9ba0a4"])}"/>'
    # parking lot surface in perspective, vanishing point above centre
    vx,vy=540,250; H=520
    def ln(x,w):
        t=(H-vy)/(T-vy); a=lambda q:vx+(q-vx)*t
        return f'<polygon points="{x-w},{T} {x+w},{T} {a(x+w):.0f},{H} {a(x-w):.0f},{H}" fill="#fff"/>'
    lines="".join(ln(x,7) for x in range(-300,1500,280))
    br=lambda x,y1,y2:f'<path d="M{x-18} {y1}H{x+18}M{x-18} {y2}H{x+18}M{x} {y1}V{y2}" stroke="#F4C430" stroke-width="8" fill="none"/>'
    svg=f'''<svg width="1080" height="1350" style="position:absolute;left:0;top:0"><rect x="0" y="{H}" width="1080" height="{T-H}" fill="#4A5057"/>{lines}
<rect x="0" y="{T}" width="1080" height="{B-T}" fill="#A9ADB1"/>{gr}<polygon points="0,{T} 1080,{T} 1080,{Rt} 0,{L}" fill="#2B2E32"/>{st}
{br(110,T+4,edge(110)-3)}{br(970,T+4,edge(970)-3)}</svg>'''
    c=lambda a,b:f'<div style="flex:1;border-top:8px solid {S.BLUE};padding-top:18px"><div data-qa="text" style="font-family:H;font-size:40px;line-height:1.2;color:{S.BLUE};white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:600;font-size:33px;line-height:1.32;margin-top:8px;white-space:nowrap">{b}</div></div>'
    return S.page("Asphalt testing",f'''<div style="position:absolute;left:64px;top:232px"><h1 data-qa="text" style="font-size:100px">Smooth asphalt<br><span style="color:{S.BLUE}">can still be thin.</span></h1></div>{svg}
<div data-qa="text" style="position:absolute;left:196px;top:676px;font-family:H;font-size:42px;color:#fff;white-space:nowrap">Asphalt</div>
<div data-qa="text" style="position:absolute;right:64px;top:772px;background:#fff;padding:8px 22px 10px;font-family:H;font-size:40px;color:{S.INK};white-space:nowrap">Gravel base</div>
<div style="position:absolute;left:64px;right:64px;top:918px;display:flex;gap:30px">{c("Thickness","Is the full<br>depth there?")}{c("Density","Was it packed<br>tight enough?")}{c("Mix","Is it the mix<br>you ordered?")}</div>''')
POSTS=[("2026-12-30/1-0900-welding-fume",fume),("2026-12-30/2-1800-asphalt",asphalt)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
