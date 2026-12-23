"""First batch: Dec 23 18:00 to Dec 26 09:00 (Edmonton). Example for daily scripts."""
import json, os, shutil
import samples_cte as S
def xmas():
    return S.page("",f'''<div class="ph" style="left:0;right:0;top:0;height:1172px;background-image:url({S.PH}edmonton-skyline-winter.jpg);background-size:2574px auto;background-position:-690px 0"></div>
<div style="position:absolute;left:64px;top:232px"><h1 data-qa="text" style="color:#fff;font-size:100px">Merry Christmas<br>from Edmonton.</h1><div class="sub" data-qa="text" style="color:#fff;font-weight:600;margin-top:10px">Wishing every crew a safe, restful holiday.</div></div>''',tagst="display:none").replace('data-qa="text"></div>','></div>')
POSTS=[("2026-12-23/2-1800-concrete",S.concrete),("2026-12-24/1-0900-road-layers",S.road),("2026-12-24/2-1800-piles",S.pile),("2026-12-25/1-0900-christmas",xmas),("2026-12-25/2-1800-water",S.water),("2026-12-26/1-0900-noise",S.noise)]
if __name__=="__main__":
    rep=S.render([(n.replace("/","_"),f) for n,f in POSTS],"/tmp/"); print(json.dumps(rep,indent=1))
    for n,_ in POSTS:
        d=f"{S.ROOT}/cte/posts/{n}.jpg"; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy("/tmp/"+n.replace("/","_")+".jpg",d)
