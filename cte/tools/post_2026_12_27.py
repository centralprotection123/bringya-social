"""Dec 27 (Edmonton): 09:00 construction monitoring (photo), 18:00 Proctor curve (diagram)."""
import json, os, shutil
import samples_cte as S
def monitoring():
    cell=lambda a,b:f'<div style="flex:1;border-top:6px solid {S.PALE};padding-top:16px;color:#fff"><div data-qa="text" style="font-weight:800;font-size:38px;white-space:nowrap">{a}</div><div data-qa="text" style="font-weight:500;font-size:31px;line-height:1.3;margin-top:4px">{b}</div></div>'
    return S.page("Construction monitoring",f'''<div class="ph" style="left:0;right:0;top:0;height:650px;background-image:url({S.PH}cte-power-trowel-slab.jpg);background-size:1200px auto;background-position:-40px 0"></div>
<div style="position:absolute;left:0;right:0;top:650px;bottom:0;background:{S.DEEP}"></div>
<div class="col" style="bottom:218px"><h1 data-qa="text" style="color:#fff;font-size:88px">Can’t be on site<br><span style="color:{S.PALE}">every day?</span></h1>
<div class="sub" data-qa="text" style="color:#fff;margin:6px 0 28px">Get independent checks on your project.</div>
<div style="display:flex;gap:32px">{cell("Inspect","The work on site")}{cell("Test","The materials used")}{cell("Document","The results, on file")}</div></div>''')
def proctor():
    # schematic moisture-density curve; no scale, no values
    x0,y0,x1,y1=130,1040,1016,600
    pts=[(x0+40+i*(x1-x0-110)/60,0) for i in range(61)]
    cx=(pts[0][0]+pts[-1][0])/2; hw=(pts[-1][0]-pts[0][0])/2
    line=" ".join(f"{x:.1f},{690+230*abs((x-cx)/hw)**1.9:.1f}" for x,_ in pts)
    dots="".join(f'<circle cx="{cx+k*hw:.0f}" cy="{690+230*abs(k)**1.9:.0f}" r="13" fill="{S.BLUE}"/>' for k in (-.92,-.5,.5,.92))
    t=lambda st,s:f'<div data-qa="text" style="position:absolute;white-space:nowrap;{st}">{s}</div>'
    return S.page("Compaction testing",f'''<div style="position:absolute;left:64px;top:216px"><h1 data-qa="text" style="font-size:88px">Most soils have<br>a <span style="color:{S.BLUE}">sweet spot.</span></h1>
<div class="sub" data-qa="text" style="margin-top:4px">The Proctor test finds the moisture<br>where soil packs the tightest.</div></div>
<div style="position:absolute;left:64px;right:64px;top:538px;height:602px;background:#fff"></div>
<svg width="1080" height="1350" style="position:absolute;left:0;top:0"><rect x="{cx-85}" y="690" width="170" height="{y0-690}" fill="{S.PALE}" opacity=".45"/>
<path d="M{x0} 590V{y0}H{x1-20}" fill="none" stroke="{S.INK}" stroke-width="5"/>
<polyline points="{line}" fill="none" stroke="{S.BLUE}" stroke-width="11" stroke-linecap="round"/>{dots}<circle cx="{cx}" cy="690" r="24" fill="#fff" stroke="{S.BLUE}" stroke-width="11"/></svg>
{t(f"left:{cx-250}px;width:500px;text-align:center;top:602px;font-family:H;font-size:42px;color:{S.BLUE}","Packs tightest here")}
{t("left:160px;top:976px;font-weight:700;font-size:34px","Too dry")}{t("right:104px;top:976px;font-weight:700;font-size:34px","Too wet")}
{t(f"left:{cx-200}px;width:400px;text-align:center;top:1062px;font-weight:600;font-size:32px","More moisture →")}
{t("left:98px;top:815px;font-weight:600;font-size:30px;transform:translate(-50%,-50%) rotate(-90deg)","Denser →")}''')
POSTS=[("2026-12-27/1-0900-monitoring",monitoring),("2026-12-27/2-1800-proctor",proctor)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
