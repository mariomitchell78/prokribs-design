"""Showcase pages for the V2 site: index.html (directory) and journeys.html (workflow player)."""
import json

CSS = """
:root{--bg:#050506;--panel:#0E1013;--card:#14171B;--line:#24282E;--text:#F4F6F8;--muted:#9AA1AC;--accent:#268EF1;--accent-text:#5AAAF5;--soft:rgba(38,142,241,.14);--ok:#3FCF8E;--warn:#F0B44C;--fut:#B58CFF}
:root[data-theme=light]{--bg:#F2F4F7;--panel:#FFFFFF;--card:#FFFFFF;--line:#DDE1E6;--text:#0A0B0D;--muted:#5A616C;--accent:#268EF1;--accent-text:#1A6FC4;--soft:#E3F0FD;--ok:#13804F;--warn:#946200;--fut:#6B3FC7}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:400 14px/1.45 Inter,system-ui,sans-serif}
a{color:inherit;text-decoration:none}
header{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.wrap{max-width:1320px;margin:0 auto;padding:0 16px}
.top{display:flex;align-items:center;gap:14px;height:60px}.top img{height:26px}.top .sp{flex:1}
.btn{height:34px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--text);font:600 12px Inter,sans-serif;cursor:pointer;display:inline-flex;align-items:center;gap:6px}
.btn.on{background:var(--accent);border-color:var(--accent);color:#000}
.bar{display:flex;flex-wrap:wrap;gap:8px;padding:10px 0 12px;align-items:center}
input,select{height:36px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--text);padding:0 10px;font:500 13px Inter,sans-serif}
input{flex:1;min-width:200px}
h1{font:700 30px/1.15 Outfit,Inter,sans-serif;margin:28px 0 6px}h2{font:700 20px Outfit,Inter,sans-serif;margin:34px 0 12px}
.lede{color:var(--muted);max-width:720px;margin:0}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin:18px 0 4px}
.stat{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 14px}.stat b{display:block;font:800 24px Outfit,Inter,sans-serif}.stat span{color:var(--muted);font-size:12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(176px,1fr));gap:14px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden;display:flex;flex-direction:column;transition:transform .12s}
.card:hover{transform:translateY(-2px);border-color:var(--accent)}
.thumb{aspect-ratio:390/844;background:var(--card);position:relative;overflow:hidden}.thumb .spr{position:absolute;inset:0;background-repeat:no-repeat}
.badge{position:absolute;top:8px;left:8px;padding:3px 8px;border-radius:999px;font:700 10px Inter,sans-serif;letter-spacing:.4px}
.b-new{background:var(--accent);color:#000}.b-imp{background:var(--warn);color:#000}
.meta{padding:10px 12px 12px;display:flex;flex-direction:column;gap:6px}.meta .t{font-weight:600;font-size:13px}.meta .n{color:var(--muted);font-size:11px}
.tags{display:flex;flex-wrap:wrap;gap:4px}.tag{font-size:10px;font-weight:600;padding:2px 7px;border-radius:999px;background:var(--soft);color:var(--accent-text)}
.tag.p0{background:rgba(63,207,142,.15);color:var(--ok)}.tag.fut{background:rgba(181,140,255,.15);color:var(--fut)}.tag.dec{background:rgba(240,180,76,.16);color:var(--warn)}
.mods{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 0}
.jl{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px}
.jc{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:4px}.jc:hover{border-color:var(--accent)}.jc span{color:var(--muted);font-size:12px}
.empty{color:var(--muted);padding:40px 0;text-align:center}
footer{color:var(--muted);font-size:12px;padding:40px 0}
@media(max-width:600px){header{position:static}.btn{white-space:nowrap;padding:0 10px}select{flex:1 1 40%}h1{font-size:24px}.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.top .hide{display:none}}
"""

THEME_JS = """
const root=document.documentElement;function getT(){try{return localStorage.getItem('pk-theme')}catch(e){return null}}
function setT(t){root.dataset.theme=t==='Light'?'light':'dark';try{localStorage.setItem('pk-theme',t)}catch(e){}document.querySelectorAll('[data-tt]').forEach(b=>b.textContent=t==='Light'?'Dark page':'Light page');if(window.onTheme)onTheme(t)}
const T0=getT()||(root.dataset.theme==='light'?'Light':root.dataset.theme==='dark'?'Dark':null)||(matchMedia('(prefers-color-scheme: light)').matches?'Light':'Dark');setT(T0);
"""


def index_html(screens, modules, journeys, improved):
    pos = {}
    for s in screens:
        pos.setdefault(s["module"], []).append(s["name"])
    data = [{k: s.get(k, "") for k in ("name", "title", "module", "role", "purpose", "priority", "scope", "new")}
            | {"imp": s["name"] in improved, "i": pos[s["module"]].index(s["name"]), "n": len(pos[s["module"]])} for s in screens]
    n_new = sum(1 for s in screens if s["new"])
    n_core = sum(1 for s in screens if s.get("scope") == "Core")
    mods = sorted({s["module"] for s in screens})
    roles = ["Athlete", "Host", "Team housing coordinator", "Administrator", "Restricted administrator", "All roles", "Product team"]
    opt = lambda vals, lab: "".join(f'<option value="{v}">{lab(v)}</option>' for v in vals)
    jl = "".join(f'<a class="jc" href="journeys.html#{j}"><b>{t}</b><span>{r} · {len(st)} steps</span></a>' for j, t, r, st in journeys)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ProKribs App Design V2</title><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><div class="wrap"><div class="top"><img id="logo" src="logo-dark.png" alt="ProKribs"><span class="sp"></span>
<a class="btn" href="DemoHub.html?theme=Dark">Try the prototype</a><a class="btn hide" href="#journeys">Journeys</a><button class="btn" data-tt onclick="setT(root.dataset.theme==='light'?'Dark':'Light')">Light page</button></div>
<div class="bar"><input id="q" type="search" placeholder="Search {len(screens)} screens by name, purpose or module" aria-label="Search screens">
<select id="fm" aria-label="Module"><option value="">All modules</option>{opt(mods, lambda m: modules.get(m, m))}</select>
<select id="fr" aria-label="Role"><option value="">All roles</option>{opt(roles, lambda r: r)}</select>
<select id="fp" aria-label="Priority"><option value="">Any priority</option>{opt(["P0", "P1", "P2", "P3"], lambda p: p)}</select>
<select id="fs" aria-label="Scope"><option value="">Core and future</option>{opt(["Core", "Future", "Decision", "Prototype"], lambda p: p)}</select>
<select id="fn" aria-label="Status"><option value="">All screens</option><option value="new">New in V2</option><option value="imp">Improved in V2</option><option value="orig">Original V1</option></select>
<button class="btn" id="pv" aria-pressed="false">Previews: Dark</button></div></div></header>
<main class="wrap">
<h1>ProKribs app design, V2</h1>
<p class="lede">Every screen of the athlete, host, team and admin app. Light and dark are two themes of the same screen, so each is counted once. All names and amounts are fictional demo data.</p>
<div class="stats"><div class="stat"><b>{len(screens)}</b><span>Unique screens</span></div><div class="stat"><b>{len(screens) - n_new}</b><span>Original V1</span></div>
<div class="stat"><b>{n_new}</b><span>New in V2</span></div><div class="stat"><b>{len(improved)}</b><span>V1 screens improved</span></div>
<div class="stat"><b>{len(mods)}</b><span>Modules</span></div><div class="stat"><b>{len(journeys)}</b><span>End to end journeys</span></div>
<div class="stat"><b>{n_core}</b><span>Core scope</span></div></div>
<h2 id="journeys">Journeys</h2><div class="jl">{jl}</div>
<h2>Screens <span id="cnt" style="color:var(--muted);font-size:14px;font-weight:500"></span></h2>
<div class="grid" id="g"></div><div class="empty" id="none" hidden>No screens match these filters.</div>
<footer>Design prototype only. No real payments, identity checks or legal terms. Pending business decisions are marked in the screens.</footer></main>
<script>
{THEME_JS}
const S={json.dumps(data)};const M={json.dumps(modules)};
let pv='Dark';const g=document.getElementById('g');
function onTheme(t){{document.getElementById('logo').src=t==='Light'?'logo-light.png':'logo-dark.png'}}onTheme(T0);
function tag(c,t){{return '<span class="tag '+c+'">'+t+'</span>'}}
function render(){{const q=document.getElementById('q').value.toLowerCase().trim(),fm=fmv.value,fr=frv.value,fp=fpv.value,fs=fsv.value,fn=fnv.value;
const L=S.filter(s=>(!q||(s.title+' '+s.name+' '+s.purpose+' '+(M[s.module]||'')).toLowerCase().includes(q))&&(!fm||s.module===fm)&&(!fr||s.role.includes(fr))&&(!fp||s.priority===fp)&&(!fs||s.scope===fs)
&&(!fn||(fn==='new'&&s.new)||(fn==='imp'&&s.imp)||(fn==='orig'&&!s.new)));
document.getElementById('cnt').textContent=L.length+' of '+S.length;document.getElementById('none').hidden=L.length>0;
g.innerHTML=L.map(s=>'<a class="card" href="'+s.name+'.html?theme='+pv+'"><div class="thumb"><div class="spr" style="background-image:url(thumbs/'+pv+'-'+s.module+'.jpg);background-size:'+(s.n*100)+'% 100%;background-position:'+(s.n>1?s.i/(s.n-1)*100:0)+'% 0"></div>'+(s.new?'<span class="badge b-new">NEW</span>':s.imp?'<span class="badge b-imp">IMPROVED</span>':'')+'</div>'
+'<div class="meta"><span class="t">'+s.title+'</span><span class="n">'+(M[s.module]||s.module)+' · '+s.role+'</span><div class="tags">'+tag(s.priority==='P0'?'p0':'',s.priority)+(s.scope==='Future'?tag('fut','Future'):s.scope==='Decision'?tag('dec','Decision'):s.scope==='Prototype'?tag('','Prototype'):tag('','Core'))+'</div></div></a>').join('')}}
const fmv=document.getElementById('fm'),frv=document.getElementById('fr'),fpv=document.getElementById('fp'),fsv=document.getElementById('fs'),fnv=document.getElementById('fn');
['q','fm','fr','fp','fs','fn'].forEach(i=>document.getElementById(i).addEventListener('input',render));
document.getElementById('pv').onclick=e=>{{pv=pv==='Dark'?'Light':'Dark';e.target.textContent='Previews: '+pv;e.target.setAttribute('aria-pressed',pv==='Light');render()}};
const h=new URLSearchParams(location.search);if(h.get('module'))fmv.value=h.get('module');render();
</script></body></html>"""


def journeys_html(journeys, titles):
    data = [{"id": j, "title": t, "roles": r, "steps": [{"n": n, "t": titles.get(n, n)} for n in st]} for j, t, r, st in journeys]
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ProKribs Journeys</title><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}
.lay{{display:grid;grid-template-columns:300px 1fr;gap:24px;padding:20px 0 40px}}
.side{{display:flex;flex-direction:column;gap:6px}}.side a{{padding:10px 12px;border-radius:12px;border:1px solid var(--line);background:var(--panel);font-weight:600;font-size:13px}}.side a.on{{border-color:var(--accent);background:var(--soft)}}
.stage{{display:flex;gap:24px;align-items:flex-start;flex-wrap:wrap}}
.phone{{width:390px;height:844px;border:0;border-radius:36px;box-shadow:0 0 0 1px var(--line);background:var(--card);flex-shrink:0}}
.steps{{flex:1;min-width:240px;display:flex;flex-direction:column;gap:6px}}.steps button{{text-align:left;padding:9px 12px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--text);font:500 13px Inter,sans-serif;cursor:pointer;display:flex;gap:10px}}
.steps button.on{{border-color:var(--accent);background:var(--soft)}}.steps i{{font-style:normal;color:var(--muted);width:20px}}
.nav{{display:flex;gap:8px;margin:4px 0 10px}}
@media(max-width:900px){{.lay{{grid-template-columns:1fr}}.phone{{width:100%;max-width:390px;height:760px}}}}
</style></head><body>
<header><div class="wrap"><div class="top"><a class="btn" href="index.html">All screens</a><span class="sp"></span><button class="btn" data-tt onclick="setT(root.dataset.theme==='light'?'Dark':'Light')">Light page</button></div></div></header>
<main class="wrap"><div class="lay"><nav class="side" id="side" aria-label="Journeys"></nav>
<section><h1 id="jt" style="margin-top:0"></h1><p class="lede" id="jr"></p><div class="nav"><button class="btn" id="prev">Previous</button><button class="btn on" id="next">Next step</button><a class="btn" id="open" target="_blank">Open screen</a></div>
<div class="stage"><iframe class="phone" id="ph" title="Journey step"></iframe><div class="steps" id="steps"></div></div></section></div></main>
<script>
{THEME_JS}
const J={json.dumps(data)};let j=0,i=0;
function cur(){{return root.dataset.theme==='light'?'Light':'Dark'}}
function show(){{const J0=J[j],st=J0.steps[i];document.getElementById('jt').textContent=J0.title;document.getElementById('jr').textContent=J0.roles+' · step '+(i+1)+' of '+J0.steps.length+': '+st.t;
const u=st.n+'.html?theme='+cur();document.getElementById('ph').src=u+'&thumb=1';document.getElementById('open').href=u;
document.getElementById('steps').innerHTML=J0.steps.map((s,k)=>'<button class="'+(k===i?'on':'')+'" onclick="i='+k+';show()"><i>'+(k+1)+'</i>'+s.t+'</button>').join('');
document.getElementById('side').innerHTML=J.map((x,k)=>'<a href="#'+x.id+'" class="'+(k===j?'on':'')+'">'+x.title+'</a>').join('');
document.getElementById('prev').disabled=i===0;document.getElementById('next').disabled=i===J0.steps.length-1}}
function route(){{const k=J.findIndex(x=>'#'+x.id===location.hash);j=k<0?0:k;i=0;show()}}
window.onhashchange=route;document.getElementById('prev').onclick=()=>{{if(i>0){{i--;show()}}}};document.getElementById('next').onclick=()=>{{if(i<J[j].steps.length-1){{i++;show()}}}};
window.onTheme=()=>{{if(J.length)show()}};route();
</script></body></html>"""
