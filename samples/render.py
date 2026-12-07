"""Render sample HTML to JPG with QA. Usage: python3 render.py file.html W H"""
import sys, os, pathlib
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", "/opt/pw-browsers")
from playwright.sync_api import sync_playwright
src, W, H = pathlib.Path(sys.argv[1]).resolve(), int(sys.argv[2]), int(sys.argv[3])
tall = H > 1500
JS = """([W,H,tall]) => {
 const out=[], T=[...document.querySelectorAll('[data-qa="text"]')];
 const z = tall ? {t:250,b:H-300,r:W-140,l:60} : {t:56,b:H-50,r:W-56,l:56};
 const hit=(a,b)=>a.left<b.right-2&&a.right>b.left+2&&a.top<b.bottom-2&&a.bottom>b.top+2;
 const all=[...T, ...document.querySelectorAll('.badge,.logo-plain')];
 for(const e of all){const r=e.getBoundingClientRect();
   if(r.left<z.l-1||r.top<z.t-1||r.right>z.r+1||r.bottom>z.b+1) out.push('outside safe zone: '+(e.className||e.tagName)+' '+e.textContent.trim().slice(0,30)+' '+JSON.stringify([r.left|0,r.top|0,r.right|0,r.bottom|0]));}
 for(const t of T){ if(t.scrollWidth>t.clientWidth+2&&getComputedStyle(t).overflow!=='visible') out.push('clipped: '+t.textContent.slice(0,30));}
 for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++){const a=all[i],b=all[j];
   if(a.contains(b)||b.contains(a))continue; if(hit(a.getBoundingClientRect(),b.getBoundingClientRect()))
   out.push('overlap: '+a.textContent.trim().slice(0,20)+' / '+b.textContent.trim().slice(0,20));}
 const img=document.querySelector('.badge img,.logo-plain img'); if(!img||!img.naturalWidth) out.push('logo missing');
 return out;}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
    pg.goto(src.as_uri()); pg.wait_for_load_state("networkidle"); pg.wait_for_timeout(200)
    probs = pg.evaluate(JS, [W, H, tall])
    out = str(src.with_suffix(".jpg")); pg.screenshot(path=out, type="jpeg", quality=92); b.close()
print(out, "QA FAILED" if probs else "QA passed"); [print(" -", x) for x in probs]
