"""Jan 3 (Edmonton): 09:00 plate load test (crane photo standing on a drawn base), 18:00 lighting survey (day bar to scale)."""
import json, os, random, math, shutil
import samples_cte as S
def plate():
    R=random.Random(3); G=806; s=""
    for _ in range(1100):
        x,y,r=R.uniform(0,1080),R.uniform(G+10,1170),R.uniform(3,8); k=R.randint(5,7)
        if y>892: continue
        p=" ".join(f"{x+r*math.cos(6.283*i/k):.0f},{y+r*.8*math.sin(6.283*i/k):.0f}" for i in range(k)); s+=f'<polygon points="{p}" fill="{R.choice(["#343a41","#3f464e","#2c3137"])}"/>'
    col=lambda a,b:f'<div style="flex:1;border-top:6px solid {S.PALE};padding-top:14px"><div data-qa="text" style="font-family:H;font-size:42px;line-height:1.25;color:{S.PALE}">{a}</div><div data-qa="text" style="font-weight:600;font-size:32px;line-height:1.3;color:#fff;margin-top:4px;white-space:nowrap">{b}</div></div>'
    return S.page("Plate load testing",f'''<div style="position:absolute;left:0;top:0;width:1080px;height:{G}px;overflow:hidden;background:#151a26"><div style="position:absolute;left:0;top:-90px;width:1400px;height:933px;transform:translateX(-55px) scaleX(-1);background:url({S.PH}cte-crane-cloudy.jpg);background-size:100% 100%"></div><div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,18,28,.62) 0 45%,rgba(14,18,28,0) 66%)"></div></div>
<div style="position:absolute;left:64px;top:300px"><h1 data-qa="text" style="color:#fff;font-size:104px;white-space:nowrap">Big lift<br>ahead?<br><span style="color:{S.PALE}">Test the<br>ground.</span></h1></div>
<div style="position:absolute;left:0;right:0;top:{G}px;bottom:0;background:{S.INK}"></div>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0">{s}<rect x="0" y="{G}" width="1080" height="10" fill="#A9ADB1"/></svg>
<div style="position:absolute;left:64px;right:64px;top:940px;display:flex;gap:32px">{col("Plate","Steel, set flat<br>on the ground")}{col("Load","Added in steps<br>with a jack")}{col("Reading","How far the<br>plate settles")}</div>''',tagst=f"background:#fff;color:{S.INK}")
def light():
    X0,X1,H0,H1=64,1016,6,21; x=lambda h:X0+(X1-X0)*(h-H0)/(H1-H0)
    up,dn=x(9+50/60),x(17+27/60); T,B=590,800
    s=f'<rect x="0" y="{T}" width="1080" height="{B-T}" fill="#0B1D3A"/><rect x="{up:.0f}" y="{T}" width="{dn-up:.0f}" height="{B-T}" fill="#FFE9A8"/>'
    sx=(up+dn)/2; s+=f'<circle cx="{sx:.0f}" cy="{T+74}" r="34" fill="#F4B400"/>'
    for i in range(8):
        a=i*math.pi/4; s+=f'<path d="M{sx+46*math.cos(a):.0f} {T+74+46*math.sin(a):.0f}L{sx+62*math.cos(a):.0f} {T+74+62*math.sin(a):.0f}" stroke="#F4B400" stroke-width="8"/>'
    t=""
    for h,l in ((8,"8 a.m."),(12,"Noon"),(19,"7 p.m.")):
        s+=f'<rect x="{x(h)-2:.0f}" y="{B}" width="4" height="16" fill="{S.INK}"/>'
        t+=f'<div data-qa="text" style="position:absolute;left:{x(h)-70:.0f}px;width:140px;text-align:center;top:{B+20}px;font-weight:700;font-size:31px;white-space:nowrap">{l}</div>'
    def w(a,b,y,c,txt): return f'<div data-qa="text" style="position:absolute;left:{a:.0f}px;width:{b-a:.0f}px;top:{y}px;text-align:center;font-weight:800;font-size:32px;line-height:1.2;color:{c};white-space:nowrap">{txt}</div>'
    t+=w(62,up,T+66,"#fff","Sunrise<br>about 9:50")+w(up,dn,T+150,S.INK,"Daylight")+w(dn,1018,T+66,"#fff","Sunset<br>about 5:30")
    c=lambda a:f'<div style="flex:1;background:{S.BLUE};height:112px;display:flex;align-items:center;justify-content:center"><div data-qa="text" style="font-weight:800;font-size:36px;color:#fff;white-space:nowrap">{a}</div></div>'
    return S.page("Lighting assessment",f'''<div style="position:absolute;inset:0;background:{S.GREY}"></div>
<div style="position:absolute;left:64px;top:236px"><h1 data-qa="text" style="font-size:92px;white-space:nowrap">Still dark at 9?<br><span style="color:{S.BLUE}">Measure the light.</span></h1>
<div class="sub" data-qa="text" style="margin-top:14px;white-space:nowrap">Edmonton daylight, first week of January</div></div>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0">{s}</svg>{t}
<div data-qa="text" style="position:absolute;left:64px;top:914px;font-weight:700;font-size:36px;white-space:nowrap">Where we can take readings</div>
<div style="position:absolute;left:64px;right:64px;top:980px;display:flex;gap:20px">{c("Work areas")}{c("Walkways")}{c("Loading docks")}</div>''')
POSTS=[("2027-01-03/1-0900-plate-load",plate),("2027-01-03/2-1800-lighting",light)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
