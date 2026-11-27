"""Generiše hero sliku i naslovne slike recepata (SVG -> PNG preko Playwright-a -> WebP).
Pokretanje: python3 src/art/art.py  (zahteva playwright + Pillow)"""
import random, math, pathlib, subprocess, json, base64
ROOT=pathlib.Path(__file__).resolve().parents[2]
OUT=ROOT/'src'/'art'/'out'; OUT.mkdir(parents=True,exist_ok=True)
rnd=random.Random(7)

def flakes(n,x0,y0,x1,y1,colors=('#e9dcc3','#f1e7d3','#dccbaa','#f7efe0'),smin=4,smax=11,op=(.55,.95)):
    s=[]
    for _ in range(n):
        x=rnd.uniform(x0,x1);y=rnd.uniform(y0,y1);w=rnd.uniform(smin,smax);h=w*rnd.uniform(.35,.7);a=rnd.uniform(0,180)
        s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{w:.1f}" ry="{h:.1f}" transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="{rnd.choice(colors)}" opacity="{rnd.uniform(*op):.2f}"/>')
    return ''.join(s)

def seeds(n,x0,y0,x1,y1,kind='sesame'):
    s=[]
    for _ in range(n):
        x=rnd.uniform(x0,x1);y=rnd.uniform(y0,y1);a=rnd.uniform(0,180)
        if kind=='sesame': s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="2.6" transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="#f6ecd2"/>')
        elif kind=='sun': s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="4" transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="#8a7a5e" stroke="#5f523d" stroke-width="1"/>')
        elif kind=='flax': s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="3" transform="rotate({a:.0f} {x:.1f} {y:.1f})" fill="#7a4a2a"/>')
        elif kind=='chia': s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="#3d3a36" opacity=".8"/>')
    return ''.join(s)

def plantago(x,y,sc=1,col='#5f8f3e'):
    # stabljika sa klasom (Plantago ovata)
    spike=''.join(f'<ellipse cx="{x+rnd.uniform(-7,7)*sc:.1f}" cy="{y-170*sc-i*9*sc:.1f}" rx="{7*sc:.1f}" ry="{5*sc:.1f}" fill="#cdbf8f" stroke="#a79a6a" stroke-width="1"/>' for i in range(11))
    leaves=f'<path d="M{x} {y} C{x-60*sc} {y-60*sc} {x-90*sc} {y-120*sc} {x-70*sc} {y-200*sc} C{x-40*sc} {y-130*sc} {x-20*sc} {y-70*sc} {x} {y}Z" fill="{col}" opacity=".85"/>'\
           f'<path d="M{x} {y} C{x+50*sc} {y-50*sc} {x+90*sc} {y-100*sc} {x+80*sc} {y-180*sc} C{x+45*sc} {y-120*sc} {x+20*sc} {y-60*sc} {x} {y}Z" fill="{col}" opacity=".7"/>'
    stem=f'<path d="M{x} {y} Q{x+6*sc} {y-120*sc} {x} {y-260*sc}" stroke="#7a9b4f" stroke-width="{4*sc:.1f}" fill="none" stroke-linecap="round"/>'
    return leaves+stem+spike

def page(svg,w,h,extra=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0}}body{{width:{w}px;height:{h}px;overflow:hidden}}{extra}</style></head><body>{svg}</body></html>'

prod=base64.b64encode((ROOT/'src'/'pakovanje-50g-cutout.png').read_bytes()).decode()

# ---------- HERO 1200x1000 ----------
W,H=1200,1000
hero_svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;inset:0">
<defs>
 <radialGradient id="bg" cx="60%" cy="35%" r="85%"><stop offset="0" stop-color="#fbf7ee"/><stop offset="1" stop-color="#efe4cf"/></radialGradient>
 <linearGradient id="glass" x1="0" x2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".6"/><stop offset=".5" stop-color="#ffffff" stop-opacity=".12"/><stop offset="1" stop-color="#ffffff" stop-opacity=".5"/></linearGradient>
 <linearGradient id="gel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efe3c6" stop-opacity=".85"/><stop offset="1" stop-color="#d9c79f" stop-opacity=".95"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<path d="M420 40 C800 -20 1180 120 1160 480 C1140 820 860 1000 560 980 C300 960 180 760 230 560 C280 360 180 90 420 40Z" fill="#cfe3b8" opacity=".8"/>
<path d="M470 110 C760 70 1080 180 1070 470 C1060 760 830 910 580 905" fill="none" stroke="#9cc27a" stroke-width="3" opacity=".6"/>
<g opacity=".95">{plantago(1060,1000,1.3)}{plantago(1130,1010,1.0,'#6f9f48')}{plantago(990,1015,.85,'#82ad57')}</g>
<g transform="translate(150 470)">
 <ellipse cx="90" cy="405" rx="120" ry="18" fill="#6b5a36" opacity=".14"/>
 <path d="M0 0 L180 0 L160 400 L20 400 Z" fill="#e8f3f6" opacity=".6"/>
 <path d="M12 150 L168 150 L160 400 L20 400 Z" fill="url(#gel)"/>
 {flakes(70,30,170,150,390,smin=2,smax=5)}
 <path d="M0 0 L180 0 L160 400 L20 400 Z" fill="url(#glass)" stroke="#ffffff" stroke-width="3" opacity=".9"/>
 <ellipse cx="90" cy="150" rx="78" ry="9" fill="#f6edd9" opacity=".9"/>
</g>
<g transform="translate(560 900) rotate(-8)">
 <rect x="-40" y="-14" width="380" height="28" rx="14" fill="#c08a52"/>
 <ellipse cx="-110" cy="0" rx="110" ry="72" fill="#c9965e"/>
 <ellipse cx="-110" cy="-4" rx="92" ry="56" fill="#b47c45"/>
 <ellipse cx="-110" cy="-16" rx="86" ry="44" fill="#efe3c9"/>
 {flakes(180,-190,-55,-30,10,smin=4,smax=9,op=(.8,1))}
</g>
{flakes(140,40,880,1000,995)}
{flakes(50,20,300,200,460,smin=3,smax=7)}
</svg>'''
hero_html=hero_svg+f'<img src="data:image/png;base64,{prod}" style="position:absolute;left:470px;top:95px;height:700px;transform:rotate(-5deg);filter:drop-shadow(0 22px 26px rgba(107,90,54,.28))">'
(OUT/'hero.html').write_text(page(hero_html,W,H,'body{position:relative;background:#f3ebdb}'))

# ---------- RECIPE COVERS 1200x800 ----------
def cover(name,bg,accent,body):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800">
<defs><filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="16" stdDeviation="18" flood-color="#3a2e1c" flood-opacity=".25"/></filter></defs>
<rect width="1200" height="800" fill="{bg}"/>
<circle cx="980" cy="120" r="260" fill="{accent}" opacity=".35"/><circle cx="160" cy="720" r="220" fill="{accent}" opacity=".25"/>
{body}</svg>'''
    (OUT/f'{name}.html').write_text(page(svg,1200,800))

board='<g filter="url(#s)"><rect x="170" y="430" width="860" height="260" rx="40" fill="#b9804a"/><rect x="190" y="445" width="820" height="230" rx="34" fill="#c8915a"/><circle cx="1000" cy="560" r="16" fill="#9a6535"/></g>'
# 1 hleb
loaf=f'''<g filter="url(#s)">
<path d="M280 470 C280 300 760 300 760 470 L760 600 C760 630 740 640 720 640 L320 640 C300 640 280 630 280 600Z" fill="#a8743f"/>
<path d="M300 470 C300 330 740 330 740 470" fill="none" stroke="#c58f55" stroke-width="10" opacity=".6"/>
{seeds(70,320,360,720,560,'sun')}{seeds(80,320,360,720,600,'sesame')}{seeds(40,320,380,720,600,'flax')}
</g>
<g filter="url(#s)"><path d="M800 640 L800 470 C800 430 840 410 880 410 L910 410 C950 410 970 440 970 470 L970 640Z" fill="#d8b27e"/><path d="M800 640 L800 470 C800 430 840 410 880 410" fill="none" stroke="#8d5d2f" stroke-width="12"/>{seeds(40,815,430,960,630,'sun')}{seeds(40,815,430,960,630,'flax')}</g>'''
cover('cover-hleb','#efe2c9','#d4a95f',board+loaf+flakes(60,120,250,1100,420,smin=3,smax=7))
# 2 keto lepinje
buns=''.join(f'''<g filter="url(#s)"><ellipse cx="{cx}" cy="{cy}" rx="150" ry="110" fill="#c98a4b"/><ellipse cx="{cx}" cy="{cy-18}" rx="140" ry="88" fill="#d9a066"/><ellipse cx="{cx-40}" cy="{cy-50}" rx="60" ry="22" fill="#e9bd85" opacity=".7"/>{seeds(60,cx-120,cy-90,cx+120,cy+40,'sesame')}</g>''' for cx,cy in [(380,430),(720,400),(560,600)])
paper='<rect x="190" y="230" width="820" height="520" rx="12" fill="#f8f3ea" transform="rotate(-3 600 490)" filter="url(#s)"/>'
cover('cover-lepinje','#dfe8d2','#9cc27a',paper+buns)
# 3 jutarnji napitak
drink=f'''<g filter="url(#s)" transform="translate(420 150)">
<path d="M0 0 L300 0 L260 560 L40 560Z" fill="#ffffff" opacity=".5"/>
<path d="M14 120 L286 120 L260 560 L40 560Z" fill="#e7d4ae"/>
<path d="M14 120 L286 120 L276 250 L24 250Z" fill="#f0e2c4"/>
{flakes(120,40,140,260,540,smin=2,smax=5)}
<path d="M0 0 L300 0 L260 560 L40 560Z" fill="none" stroke="#ffffff" stroke-width="6"/>
<rect x="190" y="-120" width="22" height="300" rx="11" fill="#7fb069" transform="rotate(14 200 30)"/>
<circle cx="250" cy="70" r="46" fill="#f6e27a" stroke="#e8cc4a" stroke-width="6"/><circle cx="250" cy="70" r="20" fill="#fff6b8"/>
</g>
<g transform="translate(190 610) rotate(-10)" filter="url(#s)"><rect x="0" y="-10" width="260" height="20" rx="10" fill="#c08a52"/><ellipse cx="-50" cy="0" rx="60" ry="40" fill="#c9965e"/><ellipse cx="-50" cy="-8" rx="48" ry="26" fill="#efe3c9"/>{flakes(60,-95,-30,-5,10,smin=3,smax=6,op=(.8,1))}</g>
{''.join(f'<g filter="url(#s)"><circle cx="{x}" cy="{y}" r="44" fill="#f7ecb5"/><circle cx="{x}" cy="{y}" r="36" fill="#fbf4d4"/>{seeds(6,x-20,y-20,x+20,y+20,"chia")}</g>' for x,y in [(860,640),(950,560),(900,710)])}'''
cover('cover-napitak','#f3e6cf','#f2c879',drink)
# 4 palačinke
pancakes=''.join(f'<ellipse cx="600" cy="{620-i*42}" rx="{300-i*4}" ry="70" fill="{c}"/>' for i,c in enumerate(['#c98a4b','#d7975a','#c98a4b','#d7975a','#c98a4b','#dba468']))
pan=f'''<g filter="url(#s)"><ellipse cx="600" cy="650" rx="380" ry="110" fill="#ffffff"/><ellipse cx="600" cy="640" rx="340" ry="92" fill="#f4f1ec"/></g>
<g filter="url(#s)">{pancakes}<path d="M380 410 C420 470 460 380 520 440 C560 480 600 400 660 450 C700 480 760 420 820 410 C800 380 400 380 380 410Z" fill="#e7a83c" opacity=".9"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="22" fill="{c}"/>' for x,y,c in [(520,380,'#b3263c'),(580,360,'#3d4f9a'),(640,385,'#b3263c'),(700,365,'#3d4f9a'),(610,400,'#7a2b8a')])}</g>
<path d="M690 470 C700 520 690 560 700 600" stroke="#e7a83c" stroke-width="16" fill="none" stroke-linecap="round" opacity=".9"/>'''
cover('cover-palacinke','#e9e1f1','#c9a8ff',pan)
# 5 puding
jar=f'''<g filter="url(#s)" transform="translate(430 170)">
<rect x="0" y="40" width="340" height="520" rx="60" fill="#ffffff" opacity=".55"/>
<path d="M14 300 L326 300 L326 500 C326 540 300 556 270 556 L70 556 C40 556 14 540 14 500Z" fill="#efe6d6"/>
{seeds(160,30,310,310,545,'chia')}
<path d="M14 220 L326 220 L326 300 L14 300Z" fill="#c2304a"/>
<path d="M14 160 L326 160 L326 220 L14 220Z" fill="#f2ead8"/>
{seeds(60,30,165,310,215,'chia')}
<rect x="0" y="40" width="340" height="520" rx="60" fill="none" stroke="#ffffff" stroke-width="8"/>
<rect x="-10" y="0" width="360" height="60" rx="18" fill="#c8a56a"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="26" fill="{c}"/>' for x,y,c in [(90,140,'#b3263c'),(150,128,'#3d4f9a'),(210,140,'#b3263c'),(260,130,'#3d4f9a')])}
<path d="M200 100 C220 60 270 60 280 90 C250 90 230 100 200 100Z" fill="#5fa04e"/><path d="M200 100 C180 60 130 60 120 90 C150 90 170 100 200 100Z" fill="#6fb05a"/>
</g>'''
cover('cover-puding','#f4dde0','#f0a0a8',jar)

# ---------- render ----------
script=f'''
const {{chromium}}=require('playwright');
(async()=>{{const b=await chromium.launch();
for (const [n,w,h] of {json.dumps([['hero',1200,1000],['cover-hleb',1200,800],['cover-lepinje',1200,800],['cover-napitak',1200,800],['cover-palacinke',1200,800],['cover-puding',1200,800]])}){{
 const p=await b.newPage({{viewport:{{width:w,height:h}},deviceScaleFactor:1}});
 await p.goto('file://{OUT}/'+n+'.html');await p.waitForTimeout(300);
 await p.screenshot({{path:'{OUT}/'+n+'.png'}});await p.close();}}
await b.close()}})();'''
(OUT/'render.js').write_text(script)
subprocess.run(['node',str(OUT/'render.js')],check=True)
from PIL import Image
IMG=ROOT/'img'
for n,sizes in [('hero',(600,1200)),('cover-hleb',(600,1200)),('cover-lepinje',(600,1200)),('cover-napitak',(600,1200)),('cover-palacinke',(600,1200)),('cover-puding',(600,1200))]:
    im=Image.open(OUT/f'{n}.png').convert('RGB')
    for w in sizes:
        im.resize((w,round(im.size[1]*w/im.size[0])),Image.LANCZOS).save(IMG/f'{n}-{w}.webp',quality=80,method=6)
    im.resize((1200,round(im.size[1]*1200/im.size[0])),Image.LANCZOS).save(IMG/f'{n}-og.jpg',quality=82) if n=='hero' else None
print('ok')
