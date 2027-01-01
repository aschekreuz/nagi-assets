"""Build the standalone font tester. Run from any directory with Python 3."""

from pathlib import Path
from base64 import b64encode
import json

root = Path(__file__).resolve().parents[2]
dest = root / "previews/Nagi-Assets.html"
families = {
    "Sora": "Нейтральный", "Nami": "Нейтральный",
    "Kaku": "Геометрический", "Kairo": "Геометрический",
    "Mochi": "Рукописный", "Fude": "Рукописный",
    "Tsuki": "С засечками", "Raijin": "Акцентный",
}
uses = {
    "Навигация": "shiki-gate home grid search panel list sort compare swipe back arrow-up chevron-right chevron-left chevron-up chevron-down external login logout more",
    "Библиотека": "screen book bookmark play pause repeat check close plus minus heart star sparkles clock history chart calendar award archive",
    "Общение": "user users add-user remove-user profile character bell chat mail reply quote flag shield ban eye eye-off smile info help settings sliders",
    "Редактор": "pencil trash pin file file-image image link upload download undo redo code code-block spoiler spoiler-block font bold italic underline strike color heading",
    "Сообщество": "club collection novel critique article forum contest ranking tierlist",
}
by_name = {key: title for title, items in uses.items() for key in items.split()}

icons = {
    name: {
        p.stem: p.read_text().strip() for p in sorted((root / "icons" / name.lower()).glob("*.svg"))
    }
    for name in ["Yomi", "Matsuri", "Shio", "Kiriko"]
}
assert all(len(s) == 90 and s.keys() == icons["Yomi"].keys() for s in icons.values())
assert icons['Kiriko'].keys() == by_name.keys()
styles = []
for n in families:
    filename = f"nagi-{n.lower()}.woff2"
    data = b64encode((root / "fonts/woff2" / filename).read_bytes()).decode()
    styles.append(
        "@font-face{font-family:"
        + n
        + ';font-display:swap;font-weight:350 800;src:url("data:font/woff2;base64,'
        + data
        + '") format("woff2"),url("https://aschekreuz.github.io/nagi/'
        + filename
        + '") format("woff2")}'
    )


def card(n):
    return f"""<article class="face"><b>Nagi {n}</b> <small>{families[n]}</small>
    <div style="font-family:{n};font-weight:var(--wt,550)">
    <div class="line">Луна над Киото</div><div class="numbers">Nagi · Аа Ёё Йй · 0123456789</div>
    </div></article>"""


motifs = {
    "user": ("Синоби", "Чёлка и поднятый шарф"),
    "bookmark": ("Umineko", "Бабочка на закладке"),
    "spoiler": ("Higurashi", "Силуэт цикады"),
    "heart": ("Хоси", "Вспышка в сердце"),
    "sparkles": ("Твоё имя", "Два следа кометы"),
    "eye": ("Наруто", "Три томоэ в глазу"),
    "more": ("Унесённые призраками", "Три сажинки"),
    "book": ("Тетрадь смерти", "Тетрадь с крестом"),
    "character": ("Они", "Маска с рогами и клыками"),
    "search": ("Кицунэби", "Лисий огонь в линзе"),
    "smile": ("Хитодама", "Улыбающийся огонёк"),
    "grid": ("Мицудомоэ", "Три вихря"),
}


def story(key):
    label, detail = motifs[key]
    return (
        f'<li>{icons["Yomi"][key]}<div><strong>{label}</strong><small>{detail}</small></div></li>'
    )


html = (
    """<!doctype html>
<html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nagi · Шрифты и иконки</title>
<style>"""
    + "".join(styles)
    + """
*{box-sizing:border-box}
body{--bg:#15161e;--card:#20222c;--ink:#fff0d6;--dim:#c0c0ca;--accent:#ff8875;--gold:#f2c683;--rule:#fff2;background:var(--bg);color:var(--ink);max-width:1180px;margin:auto;padding:0 clamp(16px,4vw,48px) 50px;font:16px/1.45 system-ui,sans-serif}
body.light{--bg:#f9f4e8;--card:#efe8d9;--ink:#262539;--dim:#615965;--accent:#ab3630;--gold:#855112;--rule:#27132d33}
header,nav,.tools,label,.brand{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
header,nav{justify-content:space-between}
header{padding:18px 0;border-bottom:1px solid var(--rule)}
.brand{font:670 20px Kairo,sans-serif}.brand svg{width:28px;height:28px;color:var(--accent)}
h1,h2{margin:0;font:630 32px/1.25 Fude,sans-serif}
h2{font:670 25px/1.2 Kairo,sans-serif}
header a{font-size:14px;color:var(--dim);text-decoration:none;padding:8px 0}
.hero{container-type:inline-size;overflow:hidden;position:relative;isolation:isolate;border-radius:18px;background:var(--card);padding:clamp(22px,3.5vw,45px);margin-top:24px}
.hero h1{max-width:68%;font-size:5.6vw;font-size:6.7cqw;margin:12px 0 10px}
.hero p{margin:0;font:480 clamp(15px,2vw,20px)/1.45 Kairo,sans-serif;max-width:64%}
.hero .label{font:600 13px Kairo,sans-serif;text-transform:uppercase;letter-spacing:.13em;color:var(--gold)}
.art{position:absolute;z-index:-1;right:-2%;top:50%;transform:translateY(-50%);width:44%;color:var(--accent)}
label,p,output{color:var(--dim);font-size:14px}
nav{margin:28px 0 14px}
button,input,summary{font:inherit;color:inherit;background:var(--card);border:0;border-radius:10px;cursor:pointer;accent-color:var(--accent);min-width:0}
button{padding:9px 14px;font-size:14px}
button[aria-pressed=true]{color:var(--bg);background:var(--accent)}
button:hover,a:hover,:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
input[type=text],input[type=search]{width:100%;padding:13px 15px;cursor:text}
input::placeholder{color:var(--dim)}
input[type=range]{width:clamp(92px,17vw,148px)}
output{font-variant-numeric:tabular-nums;min-width:3ch}
#faces{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:14px}
.face{padding:18px 20px;background:var(--card);border-radius:15px}
.face small{color:var(--dim);margin-left:7px;font:12px system-ui}
.kinds{display:flex;flex-wrap:wrap;gap:12px 28px;margin:12px 0 16px}
.kinds small{color:var(--dim);display:block;margin-bottom:6px}
.icon-filters{display:flex;gap:8px;flex-wrap:wrap}
.icon-filters input[type=search]{flex:1 1 200px}
.icon-filters select{padding:10px 12px;color:inherit;background:var(--card);border-radius:10px;border:none;font:14px system-ui}
.face b{color:var(--accent);font:600 14px system-ui}
.face:nth-child(even) b{color:var(--gold)}
.line{margin:10px 0 6px;font-size:clamp(26px,3.45vw,42px);line-height:1.35;overflow-wrap:anywhere;padding-right:.12em}
.numbers{color:var(--dim);font-size:clamp(16px,1.85vw,21px);overflow-wrap:anywhere}
#icons{display:grid;gap:7px;grid-template-columns:repeat(auto-fill,minmax(min(108px,31%),1fr))}
#icons a{display:grid;align-content:center;justify-items:center;gap:10px;text-decoration:none;border-radius:12px;background:var(--card);color:var(--accent);padding:18px 0 12px}
#icons small{font:11px monospace;overflow-wrap:anywhere;max-width:100%;color:var(--dim)}
#icons svg{height:var(--sz,32px);width:var(--sz,32px)}
#icons a:hover{color:var(--gold)}
details{margin:14px 0 22px;border-radius:12px;background:var(--card)}
summary{font-size:14px;color:var(--gold);padding:13px 16px}
ul{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(235px,100%),1fr));gap:22px 16px;margin:0;padding:14px 18px 24px}
li{display:flex;align-items:center;gap:16px;font-size:14px}
li svg{width:30px;color:var(--accent);flex:none}li small{display:block;color:var(--dim);font-size:13px}
#hint{margin:14px 0}
@media(max-width:720px){
 #faces{grid-template-columns:1fr}.line{font-size:clamp(27px,7vw,42px)}.face{padding:14px}
 .tools,header,.brand{gap:8px}button{padding:9px 11px}.brand{font-size:17px}
 .hero{padding:20px 16px}.hero .label{font-size:11px}.hero p{font-size:14px}
 .art{width:59%;right:-6%}.hero h1{font-size:8vw;font-size:9.5cqw;max-width:56%}
 header .tools{gap:12px}header a{font-size:13px}nav{margin:22px 0 12px}
}
@media(max-width:480px){header a{display:none}.hero h1{max-width:58%}.hero p{max-width:60%}}
</style><header><div class="brand">"""
    + icons["Yomi"]["grid"]
    + """ Nagi Assets</div>
<div class="tools"><a href="#fonts">Шрифты</a><a href="#sets">Иконки</a><button id="theme">Светлый фон</button></div></header>
<noscript>Для примерки откройте страницу в браузере с включённым JavaScript.</noscript>
<p id="font-error" hidden role="alert"></p>
<section class="hero" id="yomi"><div class="label">Yomi &nbsp; / &nbsp; よみ</div><h1>Ночная процессия</h1><p>Восемь шрифтов и четыре набора иконок Nagi</p>
<svg class="art" aria-hidden="true" viewBox="0 0 460 260" fill="none">
<g stroke="currentColor" stroke-width=".75" opacity=".52"><circle cx="257" cy="130" r="128"/><circle cx="257" cy="130" r="140"/><path d="M55 210Q155 140 470 24M27 239Q185 129 457 96M3 222Q195 108 439 55"/></g>
<circle cx="257" cy="130" r="110" fill="currentColor"/>
<path fill="var(--card)" d="M21 182L261 161 192 178 375 148 326 160 422 145 301 179 124 201Z" opacity=".42"/>
<path fill="var(--card)" d="M151 52Q203 66 231 91Q257 80 283 91Q310 66 363 52L341 146Q318 195 257 231Q196 195 173 146Z"/>
<path fill="var(--ink)" d="M166 68Q209 82 231 100Q257 89 283 100Q313 78 348 68L330 145Q307 191 257 216Q207 191 184 145ZM191 125Q202 163 246 147ZM323 125Q312 163 268 147Z"/>
<path fill="var(--card)" d="M241 168L257 181 273 168 257 164Z"/>
<path fill="currentColor" d="M180 82L222 108 192 112ZM334 82L292 108 322 112ZM257 99L245 122 257 138 269 122ZM200 157L225 177 238 174ZM314 157L289 177 276 174Z"/>
<path fill="var(--gold)" d="M118 82Q91 57 118 31Q112 50 128 58L130 47Q148 75 120 83Q130 70 119 64ZM376 159Q354 141 378 118Q372 134 386 140L388 132Q400 156 379 159Q389 149 378 143ZM80 134L85 146 80 158 75 146ZM398 63L402 72 398 81 394 72Z"/></svg>
</section>
<nav id="fonts"><h2>Шрифты</h2><label>Насыщенность <input type="range" id="weight" min="350" max="800" value="550"><output>550</output></label></nav>
<input type="text" id="sample" placeholder="Введите имя или фразу для сравнения" maxlength="140" aria-label="Текст для сравнения">
<section id="faces">"""
    + "".join(card(n) for n in families)
    + """</section>
<nav id="sets"><h2>Иконки</h2><label>Размер <input type="range" id="size" min="14" max="54" value="32"><output>32</output></label></nav>
<div class="kinds">
<div><small>Сдержанные</small><button aria-pressed="false" data-set="Shio">Shio</button> <button aria-pressed="false" data-set="Kiriko">Kiriko</button></div>
<div><small>Сюжетные</small><button aria-pressed="false" data-set="Matsuri">Matsuri</button> <button aria-pressed="true" data-set="Yomi">Yomi</button></div>
</div>
<details><summary>Отсылки в Yomi</summary><ul>"""
    + "".join(story(key) for key in motifs)
    + """</ul></details>
<div class="icon-filters"><select id="use" aria-label="Назначение"><option value="">Все категории</option>"""
    + "".join(f'<option>{group}</option>' for group in uses)
    + """</select><input type="search" id="filter" placeholder="Поиск по имени или отсылке" aria-label="Поиск иконок"></div>
<p id="hint" aria-live="polite"></p><section id="icons"></section>
<script>
const sets="""
    + json.dumps(icons, ensure_ascii=False)
    + """
const roles="""
    + json.dumps(by_name, ensure_ascii=False)
    + """
const notes="""
    + json.dumps(motifs, ensure_ascii=False)
    + """
const q=s=>document.querySelector(s)
let current="Yomi"
q('#theme').onclick=()=>q('#theme').textContent=document.body.classList.toggle('light')?'Тёмный фон':'Светлый фон'
q('#sample').oninput=e=>document.querySelectorAll('.line').forEach(el=>el.textContent=e.target.value||'Луна над Киото')
for(const id of ['weight','size'])q('#'+id).oninput=e=>{
 const input=e.target;input.nextElementSibling.value=input.value
 if(id==='weight')q('#faces').style.setProperty('--wt',input.value)
 else q('#icons').style.setProperty('--sz',input.value+'px')
}
function show(){
 const grid=q('#icons');grid.replaceChildren()
 const needle=q('#filter').value.trim().toLowerCase()
 q('details').hidden=current!=='Yomi'
 for(const [key,svg] of Object.entries(sets[current])){
   if(q('#use').value && roles[key]!==q('#use').value)continue
   const note=current==='Yomi'&&notes[key]?notes[key].join(' · '):''
   if(!(key+' '+note).toLowerCase().includes(needle))continue
   const a=document.createElement('a')
   a.download=key+'.svg';a.href='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg)
   a.innerHTML=svg+'<small>'+key+'</small>';a.title=note||key
   grid.append(a)
 }
 q('#hint').textContent=grid.childElementCount?current+' · '+grid.childElementCount+' из '+Object.keys(sets[current]).length+'. Нажмите на иконку, чтобы сохранить SVG.':'Совпадений нет. Попробуйте другое название.'
}
document.querySelectorAll('[data-set]').forEach(b=>b.onclick=()=>{
 current=b.dataset.set
 q('#filter').value=''
 document.querySelectorAll('[data-set]').forEach(el=>el.setAttribute('aria-pressed',el===b))
 show()
})
q('#use').onchange=show;q('#filter').oninput=show;show()
if(document.fonts){
 const warn=q('#font-error')
 for(const face of document.fonts)face.load().catch(()=>{
  if(warn.hidden)warn.textContent='Проверьте настройки веб-шрифтов. Не удалось загрузить '
  warn.hidden=false;warn.textContent+=' '+face.family
 })
}
</script></html>"""
)
dest.write_text(html)
