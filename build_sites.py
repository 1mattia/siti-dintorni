#!/usr/bin/env python3
# Genera i siti dimostrativi personalizzati v2 per le 21 aziende priorita Alta.
# Layout diversi per categoria, contenuti su misura, responsive verificato con screenshot.
import ast, csv, html, io, json, os, re, urllib.parse

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = SRC

IMG = {
 "lago_paese":"photo-1476514525535-07fb3b4ae5f1","lago_montagne":"photo-1501785888041-af3ef285b470",
 "ristorante":"photo-1517248135467-4c7edcad34c4","pizza":"photo-1513104890138-7c749659a591",
 "pizza2":"photo-1574071318508-1cdbab80d002","pasta":"photo-1551183053-bf91a1d81141",
 "pasta2":"photo-1621996346565-e3dbc646d9a9","salone":"photo-1560066984-138dadb4c035",
 "salone2":"photo-1522337660859-02fbefca4702","spa":"photo-1544161515-4ab6ce6db874",
 "spa2":"photo-1600334129128-685c5582fd35","beauty":"photo-1487412947147-5cebf100ffc2",
 "campeggio":"photo-1504280390367-361c6d9f38f4","campeggio2":"photo-1510312305653-8ed496efae75",
 "elettricista":"photo-1621905251189-08b45d6a269e","elettrico2":"photo-1473341304170-971dccb5ac1e",
 "camera_bb":"photo-1590490360182-c33d57733427","camera2":"photo-1611892440504-42a792e24d32",
 "colazione":"photo-1533089860892-a7c6f0a88666","hotel":"photo-1566073771259-6a8506099945",
 "spiaggia":"photo-1507525428034-b723cf961d3e","spiaggia2":"photo-1519046904884-53103b34b206",
 "barca":"photo-1567899378494-47b22a2ae96a","barca2":"photo-1540946485063-a40da27545f8",
 "boutique":"photo-1441986300917-64674bd600d8","vestiti":"photo-1445205170230-053b83016050",
 "agriturismo":"photo-1500076656116-558758c991c1","fattoria":"photo-1464226184884-fa280b87c399",
 "formaggi":"photo-1486297678162-eb2a19b0a32d","formaggi2":"photo-1452195100486-9cc805987862",
 "burger":"photo-1571091718767-18b5b1457add","caffe":"photo-1554118811-1e0d58224f24",
 "caffe2":"photo-1509042239860-f550ce710b93","zuppa":"photo-1547592180-85f173990554",
 "pesce":"photo-1535140728325-a4d3707eee61","pesce2":"photo-1519708227418-c8fd9a32b7a2",
 "terrazza":"photo-1414235077428-338989a2e8c0","cena":"photo-1559339352-11d035aa65de",
 "vino":"photo-1510812431401-41d2bd2722f3","vigna":"photo-1474722883778-792e7990302f",
 "lago_tramonto":"photo-1439066615861-d1af74d74000","piatto":"photo-1504674900247-0877df9cc836",
}
def img(key, w=1600):
    return f"https://images.unsplash.com/{IMG[key]}?q=80&w={w}&auto=format&fit=crop"

FONTS = [
 ("Fraunces","Inter"),("Playfair Display","Source Sans 3"),("DM Serif Display","DM Sans"),
 ("Libre Baskerville","Work Sans"),("Cormorant Garamond","Montserrat"),("Sora","Inter"),
 ("Lora","Karla"),("Marcellus","Jost"),
]
def font_url(pair):
    f1,f2 = pair
    q = lambda s: s.replace(" ","+")
    return f"https://fonts.googleapis.com/css2?family={q(f1)}:wght@500;600;700&family={q(f2)}:wght@400;500;600;700&display=swap"

CSS = """
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:var(--fb);color:#232323;background:#fff;line-height:1.65;overflow-x:hidden}
h1,h2,h3{font-family:var(--fh);line-height:1.12;margin:0 0 .55rem;font-weight:600}
h2{font-size:clamp(1.55rem,4.5vw,2.3rem)}
p{margin:.4rem 0}
img{max-width:100%;display:block}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 clamp(16px,4vw,28px)}
.ribbon{background:#141414;color:#eee;font-size:.8rem;text-align:center;padding:.5rem 1rem}
.ribbon b{color:#ffd76a}
header{position:sticky;top:0;background:color-mix(in srgb,#fff 94%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid #ececec;z-index:60}
.nav{display:flex;align-items:center;justify-content:space-between;gap:.8rem;padding:.65rem 0;min-height:56px}
.logo{font-family:var(--fh);font-weight:700;font-size:clamp(1rem,3.5vw,1.25rem);color:var(--p);text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:.6rem 0}
.links{display:flex;gap:1rem;align-items:center;font-size:.94rem}
.links a.nl{text-decoration:none;color:#444;padding:.5rem .1rem}
.links a.nl:hover{color:var(--p)}
.lang{display:flex;gap:.25rem;flex:none}
.lang button{border:1px solid #ddd;background:#fff;border-radius:999px;padding:.3rem .65rem;cursor:pointer;font-size:.8rem;min-height:36px}
.lang button.on{background:var(--p);color:#fff;border-color:var(--p)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.45rem;background:var(--p);color:#fff!important;text-decoration:none;padding:.75rem 1.35rem;border-radius:999px;font-weight:600;border:2px solid var(--p);min-height:48px;font-size:1rem;cursor:pointer}
.btn.alt{background:transparent;color:var(--p)!important}
.btn.light{background:#fff;color:var(--p)!important;border-color:#fff}
.btn.ghostw{background:rgba(255,255,255,.14);color:#fff!important;border-color:rgba(255,255,255,.6)}
.hero{position:relative;color:#fff;background:#111}
.hero .bgimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.42),rgba(0,0,0,.18) 45%,rgba(0,0,0,.5))}
.hero.split::after{display:none}
.hero .in{z-index:1}
.hero .in{position:relative;padding:clamp(3rem,10vw,5.5rem) 0 clamp(2.6rem,8vw,4.5rem)}
.zone{text-transform:uppercase;letter-spacing:.16em;font-size:.76rem;color:var(--a);font-weight:700}
.hero h1{font-size:clamp(2.1rem,8.5vw,3.9rem);margin:.45rem 0 .6rem;max-width:14ch}
.hero .tag{font-size:clamp(1.02rem,3.4vw,1.25rem);max-width:34rem}
.cta{display:flex;gap:.65rem;flex-wrap:wrap;margin-top:1.25rem}
.badges{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:1.1rem}
.badges span{background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.4);padding:.3rem .75rem;border-radius:999px;font-size:.82rem}
.hero.split{background:var(--bg);color:#232323}
.hero.split .in{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(1.2rem,4vw,3rem);align-items:center}
.hero.split .tag{color:#444}
.hero.split .ph{border-radius:22px;overflow:hidden;box-shadow:0 18px 44px rgba(0,0,0,.18)}
.hero.split .ph img{width:100%;height:100%;aspect-ratio:4/3;object-fit:cover}
.marquee{background:var(--p);color:#fff;overflow:hidden;padding:.65rem 0}
.marquee .track{display:flex;gap:2.2rem;white-space:nowrap;width:max-content;animation:mq 26s linear infinite;font-family:var(--fh);font-size:1.02rem}
.marquee span::after{content:"✦";margin-left:2.2rem;color:var(--a)}
@keyframes mq{to{transform:translateX(-50%)}}
@media(prefers-reduced-motion:reduce){.marquee .track{animation:none}}
section{padding:clamp(2.6rem,7vw,4.2rem) 0}
section.alt{background:var(--bg)}
.kicker{color:var(--p);font-weight:700;text-transform:uppercase;letter-spacing:.14em;font-size:.74rem;margin-bottom:.35rem}
.lead{max-width:44rem;color:#444;font-size:1.05rem}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:clamp(1.4rem,4vw,3rem);align-items:center}
.grid2 .ph{border-radius:20px;overflow:hidden}
.grid2 .ph img{width:100%;height:100%;aspect-ratio:4/3;object-fit:cover}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr));gap:1rem;margin-top:1.5rem}
.card{background:#fff;border:1px solid #eee;border-radius:16px;overflow:hidden;box-shadow:0 5px 20px rgba(0,0,0,.05);display:flex;flex-direction:column}
.card img{width:100%;aspect-ratio:16/10;object-fit:cover}
.card .b{padding:1.05rem 1.15rem 1.25rem}
.card h3{color:var(--p);font-size:1.12rem}
.card p{color:#555;font-size:.95rem;margin:0}
.card .meta{margin-top:.6rem;font-size:.85rem;color:var(--p);font-weight:600}
.menu{margin-top:1.4rem;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:1.6rem 2.4rem}
.menu h3{color:var(--p);border-bottom:2px solid var(--a);padding-bottom:.4rem}
.mi{display:flex;align-items:baseline;gap:.5rem;padding:.45rem 0}
.mi .n{font-weight:600}
.mi .dots{flex:1;border-bottom:2px dotted #ccc;min-width:1.2rem}
.mi .d{display:block;color:#666;font-size:.88rem;font-weight:400}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(220px,100%),1fr));gap:.8rem;margin-top:1.4rem}
.gallery button{border:0;padding:0;background:none;cursor:pointer;border-radius:14px;overflow:hidden}
.gallery img{width:100%;aspect-ratio:4/3;object-fit:cover;transition:transform .35s}
.gallery button:hover img{transform:scale(1.05)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(190px,100%),1fr));gap:1rem;margin-top:1.5rem}
.stat{background:var(--p);color:#fff;border-radius:16px;padding:1.25rem;text-align:center}
.stat b{display:block;font-family:var(--fh);font-size:clamp(1.4rem,4vw,1.9rem);color:var(--a)}
.stat span{font-size:.9rem;opacity:.93}
.bookbar{background:#fff;border:1px solid #eee;border-radius:18px;box-shadow:0 14px 36px rgba(0,0,0,.14);padding:1rem;display:grid;grid-template-columns:1fr 1fr 1fr auto;gap:.7rem;margin-top:-2.2rem;position:relative;z-index:5}
.bookbar label{font-size:.76rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:#666;display:block}
.bookbar input,.bookbar select{width:100%;padding:.65rem .7rem;border:1px solid #ddd;border-radius:10px;font:inherit;min-height:48px;background:#fff}
.bookbar .go{align-self:end}
.formcard{background:#fff;border:1px solid #eee;border-radius:18px;padding:clamp(1.1rem,3vw,1.6rem);box-shadow:0 8px 26px rgba(0,0,0,.06)}
.formcard .row{display:grid;grid-template-columns:1fr 1fr;gap:.8rem}
.formcard label{font-size:.8rem;font-weight:700;color:#555;display:block;margin-top:.7rem}
.formcard input,.formcard select,.formcard textarea{width:100%;padding:.65rem .7rem;border:1px solid #ddd;border-radius:10px;font:inherit;min-height:48px}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:1rem;margin-top:1.5rem}
.step{background:#fff;border:1px solid #eee;border-radius:16px;padding:1.2rem}
.step .num{width:42px;height:42px;border-radius:50%;background:var(--p);color:#fff;display:flex;align-items:center;justify-content:center;font-family:var(--fh);font-size:1.15rem;margin-bottom:.6rem}
details.faq{background:#fff;border:1px solid #eee;border-radius:14px;padding:.9rem 1.1rem;margin-top:.7rem}
details.faq summary{cursor:pointer;font-weight:600;color:var(--p);min-height:44px;padding:.55rem 0;display:flex;align-items:center}
details.faq p{color:#555}
.map{border:0;width:100%;height:320px;border-radius:18px}
.contact{background:#fff;border:1px solid #eee;border-radius:18px;padding:clamp(1.1rem,3vw,1.6rem);box-shadow:0 8px 26px rgba(0,0,0,.06)}
.contact .big{font-family:var(--fh);font-size:1.3rem;color:var(--p)}
.note{font-size:.85rem;color:#888}
.chips{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:1rem}
.chips span{background:var(--bg);border:1px solid #e5ddd2;color:var(--p);padding:.35rem .8rem;border-radius:999px;font-size:.86rem;font-weight:600}
footer{background:#141414;color:#ddd;padding:2.4rem 0 calc(6rem + env(safe-area-inset-bottom));font-size:.93rem}
footer .demo{color:#9a9a9a;font-size:.82rem;margin-top:1.1rem;border-top:1px solid #2c2c2c;padding-top:1rem}
.mobilebar{display:none}
dialog#lb{border:0;padding:0;background:transparent;max-width:min(94vw,900px)}
dialog#lb img{width:100%;border-radius:16px}
dialog#lb::backdrop{background:rgba(0,0,0,.75)}
@media(max-width:900px){.links a.nl{display:none}}
@media(max-width:760px){
.grid2{grid-template-columns:1fr}
.hero.split .in{grid-template-columns:1fr}
.bookbar{grid-template-columns:1fr 1fr;margin-top:1rem}
.bookbar .go{grid-column:1/-1}
.formcard .row{grid-template-columns:1fr}
.mobilebar{display:grid;grid-template-columns:1fr 1fr;position:fixed;bottom:0;left:0;right:0;z-index:70;box-shadow:0 -3px 16px rgba(0,0,0,.2);padding-bottom:env(safe-area-inset-bottom);background:var(--p)}
.mobilebar a{text-align:center;padding:.95rem .4rem;text-decoration:none;font-weight:700;color:#fff;background:var(--p);min-height:52px;display:flex;align-items:center;justify-content:center}
.mobilebar a:last-child{background:var(--a);color:#191919}
}
@media(max-width:420px){.bookbar{grid-template-columns:1fr}.cta .btn{flex:1 1 auto}}
"""

JS = """
const langBtns=document.querySelectorAll('.lang button');
function setLang(l){document.querySelectorAll('.i18n').forEach(el=>{if(!el.dataset.it)el.dataset.it=el.textContent;el.textContent=(l==='en'&&el.dataset.en)?el.dataset.en:el.dataset.it;});langBtns.forEach(b=>b.classList.toggle('on',b.dataset.lang===l));document.documentElement.lang=l;}
langBtns.forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.lang)));
const lb=document.getElementById('lb');
if(lb){document.querySelectorAll('.gallery button').forEach(b=>b.addEventListener('click',()=>{lb.querySelector('img').src=b.dataset.full;lb.showModal();}));lb.addEventListener('click',()=>lb.close());}
function sendForm(formId, kind){
  const f=document.getElementById(formId); if(!f) return;
  const get=id=>{const e=f.querySelector('[name="'+id+'"]');return e?e.value.trim():'';};
  const biz=f.dataset.biz, wa=f.dataset.wa, mail=f.dataset.mail;
  let lines=['Buongiorno, sono interessato a '+biz+'.'];
  if(kind==='stay'){lines.push('Arrivo: '+(get('in')||'da definire'),'Partenza: '+(get('out')||'da definire'),'Ospiti: '+(get('guests')||'2'));}
  if(kind==='appt'){lines.push('Servizio: '+(get('service')||''),'Giorno preferito: '+(get('day')||'da definire'),'Nome: '+(get('name')||''));}
  if(kind==='quote'){lines.push('Lavoro: '+(get('service')||''),'Dettagli: '+(get('details')||''),'Nome: '+(get('name')||''));}
  if(kind==='boat'){lines.push('Barca/servizio: '+(get('service')||''),'Data: '+(get('day')||'da definire'),'Durata: '+(get('dur')||''),'Persone: '+(get('guests')||''));}
  if(kind==='table'){lines.push('Vorrei prenotare un tavolo.','Data: '+(get('day')||'da definire'),'Persone: '+(get('guests')||''),'Nome: '+(get('name')||''));}
  const txt=encodeURIComponent(lines.join('\\n'));
  if(wa){window.open('https://wa.me/'+wa+'?text='+txt,'_blank');}
  else if(mail){window.location.href='mailto:'+mail+'?subject='+encodeURIComponent('Richiesta da '+biz)+'&body='+txt;}
  else{window.location.href='tel:+'+f.dataset.tel;}
}
"""

def wa_digits(digits):
    return digits if (digits.startswith("39") and len(digits) > 4 and digits[2] == "3") else None

def esc(s): return html.escape(str(s))

def header(b, links):
    ls = "".join(f'<a class="nl i18n" href="#{i}" data-en="{en}">{it}</a>' for i,it,en in links)
    return f"""<header><div class="wrap nav">
<a class="logo" href="#top">{esc(b['name'])}</a>
<nav class="links">{ls}
<span class="lang"><button data-lang="it" class="on">IT</button><button data-lang="en">EN</button></span>
<a class="btn" href="tel:+{b['tel']}">📞 <span class="i18n" data-en="Call">Chiama</span></a>
</nav></div></header>"""

def hero(b):
    wa = wa_digits(b['tel'])
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{b['name']} {b['addr']}")
    second = (f'<a class="btn ghostw" href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa
              else f'<a class="btn ghostw" href="{maps}" target="_blank" rel="noopener"><span class="i18n" data-en="Directions">Indicazioni</span></a>')
    badges = "".join(f"<span>{esc(x)}</span>" for x in b.get('badges',[]))
    if b.get('hero') == 'split':
        second2 = second.replace('ghostw','alt')
        return f"""<div class="hero split" id="top"><div class="wrap in">
<div><div class="zone">{esc(b['cat'])} · {esc(b['zone'])}</div>
<h1>{esc(b['name'])}</h1>
<p class="tag i18n" data-en="{esc(b['tag_en'])}">{esc(b['tag'])}</p>
<div class="cta"><a class="btn" href="#prenota">{esc(b['cta'])}</a>{second2}</div>
<div class="chips">{''.join(f'<span>{esc(x)}</span>' for x in b.get('badges',[]))}</div></div>
<div class="ph"><img src="{img(b['img'],1200)}" alt="{esc(b['name'])}"></div>
</div></div>"""
    return f"""<div class="hero" id="top"><img class="bgimg" src="{img(b['img'])}" alt="{esc(b['name'])} — {esc(b['zone'])}">
<div class="wrap in">
<div class="zone">{esc(b['cat'])} · {esc(b['zone'])}</div>
<h1>{esc(b['name'])}</h1>
<p class="tag i18n" data-en="{esc(b['tag_en'])}">{esc(b['tag'])}</p>
<div class="cta"><a class="btn light" href="#prenota">{esc(b['cta'])}</a>{second}</div>
<div class="badges">{badges}</div>
</div></div>"""

def marquee(b):
    items = b.get('marquee',[])
    if not items: return ""
    seq = "".join(f"<span>{esc(x)}</span>" for x in items)
    return f'<div class="marquee" aria-hidden="true"><div class="track">{seq}{seq}</div></div>'

def about_sec(b, alt=False):
    return f"""<section id="chi-siamo" class="{'alt' if alt else ''}"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="About us">Chi siamo</div>
<h2>{esc(b.get('about_title','Benvenuti'))}</h2>
<p class="lead">{esc(b['about'])}</p>
<p>{esc(b.get('about2',''))}</p></div>
<div class="ph"><img src="{img(b['img2'],1000)}" alt="{esc(b['name'])}" loading="lazy"></div>
</div></section>"""

def gallery_sec(b):
    g = b.get('gallery',[])
    if not g: return ""
    btns = "".join(f'<button data-full="{img(k,1400)}" aria-label="Foto {i+1}"><img src="{img(k,700)}" alt="{esc(b["name"])} — foto {i+1}" loading="lazy"></button>' for i,k in enumerate(g))
    return f"""<section><div class="wrap">
<div class="kicker i18n" data-en="Gallery">Galleria</div>
<h2 class="i18n" data-en="A look inside">Uno sguardo dentro</h2>
<div class="gallery">{btns}</div>
<p class="note i18n" data-en="Stock photos for this preview: real photos will be added with the owner.">Foto di repertorio per questa anteprima: le foto reali saranno aggiunte con il titolare.</p>
</div></section>"""

def stats_sec(b):
    st = "".join(f'<div class="stat"><b>{esc(x)}</b><span>{esc(y)}</span></div>' for x,y in b['stats'])
    return f'<div class="stats">{st}</div>'

def faq_sec(b):
    items = "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in b.get('faq',[]))
    if not items: return ""
    return f"""<section class="alt"><div class="wrap">
<div class="kicker i18n" data-en="Useful info">Info utili</div>
<h2 class="i18n" data-en="Frequently asked questions">Domande frequenti</h2>{items}</div></section>"""

def contact_sec(b):
    wa = wa_digits(b['tel'])
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{b['name']} {b['addr']}")
    embed = "https://www.google.com/maps?q=" + urllib.parse.quote(f"{b['name']} {b['addr']}") + "&output=embed"
    email_line = f'<p>✉️ <a href="mailto:{b["email"]}">{b["email"]}</a></p>' if b.get('email') else ""
    second = (f'<a class="btn alt" href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa else "")
    return f"""<section id="contatti"><div class="wrap">
<div class="kicker i18n" data-en="Contact">Contatti</div>
<h2 class="i18n" data-en="Where we are">Dove siamo</h2>
<div class="grid2">
<div class="contact"><p class="big">{esc(b['name'])}</p>
<p>📍 {esc(b['addr'])}</p>
<p>📞 <a href="tel:+{b['tel']}">{esc(b['phone'])}</a></p>{email_line}
<p class="note i18n" data-en="Opening hours: to be confirmed with the owner.">Orari di apertura: da confermare con il titolare.</p>
<div class="cta"><a class="btn" href="tel:+{b['tel']}">{esc(b['cta'])}</a>{second}<a class="btn alt" href="{maps}" target="_blank" rel="noopener"><span class="i18n" data-en="Open in Google Maps">Apri in Google Maps</span></a></div></div>
<iframe class="map" src="{embed}" loading="lazy" title="Mappa — {esc(b['name'])}" referrerpolicy="no-referrer-when-downgrade"></iframe>
</div></div></section>"""

def footer(b):
    wa = wa_digits(b['tel'])
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{b['name']} {b['addr']}")
    second = (f'<a href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa else f'<a href="{maps}" target="_blank" rel="noopener">Indicazioni</a>')
    return f"""<footer><div class="wrap">
<b>{esc(b['name'])}</b> · {esc(b['addr'])} · {esc(b['phone'])}
<div class="demo">Anteprima dimostrativa preparata da Mattia (San Nazzaro Val Cavargna) per presentare il progetto del sito. Foto di repertorio (Unsplash) da sostituire con le foto reali dell'attività; testi, orari, menu e servizi da confermare con il titolare prima della pubblicazione.</div>
</div></footer>
<div class="mobilebar"><a href="tel:+{b['tel']}">📞 Chiama</a>{second}</div>
<dialog id="lb"><img alt="Foto ingrandita"></dialog>
<script>{JS}</script>"""

def form_attrs(b, fid):
    wa = wa_digits(b['tel']) or ""
    return f'id="{fid}" data-biz="{esc(b["name"])}" data-wa="{wa}" data-mail="{b.get("email") or ""}" data-tel="{b["tel"]}"'

# ---------- sezioni per archetipo ----------
def sec_trattoria(b):
    menu_html = ""
    for cat, items in b['menu']:
        rows = "".join(f'<div class="mi"><span class="n">{esc(n)}<span class="d">{esc(d)}</span></span><span class="dots"></span></div>' for n,d in items)
        menu_html += f"<div><h3>{esc(cat)}</h3>{rows}</div>"
    cards = "".join(f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d,k in b['cards'])
    return f"""<section class="alt" id="menu"><div class="wrap">
<div class="kicker i18n" data-en="Menu">Il menu</div>
<h2 class="i18n" data-en="From our kitchen">Dalla nostra cucina</h2>
<p class="lead">{esc(b.get('menu_intro',''))}</p>
<div class="menu">{menu_html}</div>
<p class="note i18n" data-en="Demo menu: dishes and prices will be finalised with the owner.">Menu dimostrativo: piatti e prezzi definitivi saranno concordati con il titolare.</p>
</div></section>
<section><div class="wrap">
<div class="kicker i18n" data-en="Why choose us">Perché sceglierci</div>
<h2>{esc(b.get('why_title','Un posto da ricordare'))}</h2>
<div class="cards">{cards}</div>{stats_sec(b)}
</div></section>
<section class="alt" id="prenota"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="Book">Prenota</div>
<h2 class="i18n" data-en="Book your table">Prenota il tuo tavolo</h2>
<p class="lead i18n" data-en="Send the request in one tap: it arrives directly to us, no middlemen.">Invia la richiesta in un tocco: arriva direttamente a noi, senza intermediari.</p></div>
<div class="formcard"><form {form_attrs(b,'f-table')} onsubmit="event.preventDefault();sendForm('f-table','table')">
<label class="i18n" data-en="Day">Giorno</label><input type="date" name="day">
<div class="row"><div><label class="i18n" data-en="Guests">Persone</label><select name="guests"><option>2</option><option>3</option><option>4</option><option>5</option><option>6+</option></select></div>
<div><label class="i18n" data-en="Name">Nome</label><input type="text" name="name" placeholder="Il tuo nome"></div></div>
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form></div>
</div></section>"""

def sec_stay(b):
    rooms = "".join(f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="meta">{esc(m)}</p></div></div>' for t,d,k,m in b['rooms'])
    amen = "".join(f"<span>{esc(x)}</span>" for x in b.get('amenities',[]))
    near = "".join(f'<div class="card"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d in b.get('nearby',[]))
    return f"""<div class="wrap"><form class="bookbar" {form_attrs(b,'f-stay')} onsubmit="event.preventDefault();sendForm('f-stay','stay')">
<div><label class="i18n" data-en="Check-in">Arrivo</label><input type="date" name="in"></div>
<div><label class="i18n" data-en="Check-out">Partenza</label><input type="date" name="out"></div>
<div><label class="i18n" data-en="Guests">Ospiti</label><select name="guests"><option>2</option><option>3</option><option>4</option><option>5+</option></select></div>
<button class="btn go" type="submit">{esc(b['cta'])}</button></form></div>
<section id="camere"><div class="wrap">
<div class="kicker i18n" data-en="Stay">Soggiorno</div>
<h2>{esc(b.get('rooms_title','Le nostre sistemazioni'))}</h2>
<div class="cards">{rooms}</div>
<div class="chips">{amen}</div>
<p class="note i18n" data-en="Demo content: rooms, services and rates will be finalised with the owner.">Contenuti dimostrativi: sistemazioni, servizi e tariffe saranno concordati con il titolare.</p>
{stats_sec(b)}
</div></section>
<section class="alt"><div class="wrap">
<div class="kicker i18n" data-en="Around here">Nei dintorni</div>
<h2 class="i18n" data-en="Things to do nearby">Cosa fare nei dintorni</h2>
<div class="cards">{near}</div>
</div></section>
<section id="prenota"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="Direct booking">Prenotazione diretta</div>
<h2 class="i18n" data-en="Book direct, save the commissions">Prenota diretto, senza commissioni</h2>
<p class="lead i18n" data-en="Booking from this site means talking straight to us: best conditions and personal advice on your stay.">Prenotare da questo sito significa parlare direttamente con noi: condizioni migliori e consigli su misura per il tuo soggiorno.</p></div>
<div class="formcard"><form {form_attrs(b,'f-stay2')} onsubmit="event.preventDefault();sendForm('f-stay2','stay')">
<div class="row"><div><label class="i18n" data-en="Check-in">Arrivo</label><input type="date" name="in"></div>
<div><label class="i18n" data-en="Check-out">Partenza</label><input type="date" name="out"></div></div>
<label class="i18n" data-en="Guests">Ospiti</label><select name="guests"><option>2</option><option>3</option><option>4</option><option>5+</option></select>
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form></div>
</div></section>"""

def sec_beauty(b):
    rows = "".join(f'<div class="mi"><span class="n">{esc(n)}<span class="d">{esc(d)}</span></span><span class="dots"></span><span class="i18n" data-en="by appointment">su appuntamento</span></div>' for n,d in b['services'])
    opts = "".join(f"<option>{esc(n)}</option>" for n,_ in b['services'])
    cards = "".join(f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d,k in b['cards'])
    return f"""<section class="alt" id="servizi"><div class="wrap">
<div class="kicker i18n" data-en="Services">Servizi</div>
<h2>{esc(b.get('services_title','I nostri trattamenti'))}</h2>
<div class="menu"><div>{rows}</div></div>
<p class="note i18n" data-en="Demo list: services and prices will be finalised with the owner.">Elenco dimostrativo: servizi e prezzi saranno concordati con il titolare.</p>
</div></section>
<section><div class="wrap">
<div class="kicker i18n" data-en="Why choose us">Perché sceglierci</div>
<h2>{esc(b.get('why_title','Cura e attenzione'))}</h2>
<div class="cards">{cards}</div>{stats_sec(b)}
</div></section>
<section class="alt" id="prenota"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="Book">Appuntamenti</div>
<h2 class="i18n" data-en="Book your appointment">Prenota il tuo appuntamento</h2>
<p class="lead i18n" data-en="Choose the service and a day: we will confirm the time.">Scegli il servizio e un giorno: ti confermiamo noi l'orario.</p></div>
<div class="formcard"><form {form_attrs(b,'f-appt')} onsubmit="event.preventDefault();sendForm('f-appt','appt')">
<label class="i18n" data-en="Service">Servizio</label><select name="service">{opts}</select>
<div class="row"><div><label class="i18n" data-en="Preferred day">Giorno preferito</label><input type="date" name="day"></div>
<div><label class="i18n" data-en="Name">Nome</label><input type="text" name="name" placeholder="Il tuo nome"></div></div>
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form></div>
</div></section>"""

def sec_shop(b):
    cards = "".join(f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="meta">{esc(m)}</p></div></div>' for t,d,k,m in b['products'])
    chips = "".join(f"<span>{esc(x)}</span>" for x in b.get('chips',[]))
    return f"""<section class="alt" id="prodotti"><div class="wrap">
<div class="kicker i18n" data-en="Selection">La selezione</div>
<h2>{esc(b.get('products_title','I nostri prodotti'))}</h2>
<div class="chips">{chips}</div>
<div class="cards">{cards}</div>
<p class="note i18n" data-en="Demo showcase: products and prices will be finalised with the owner.">Vetrina dimostrativa: prodotti e prezzi saranno concordati con il titolare.</p>
{stats_sec(b)}
</div></section>
<section id="prenota"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="Order">Ordina</div>
<h2>{esc(b.get('order_title','Ordina e ritira in negozio'))}</h2>
<p class="lead">{esc(b.get('order_text',''))}</p></div>
<div class="formcard"><form {form_attrs(b,'f-order')} onsubmit="event.preventDefault();sendForm('f-order','quote')">
<label class="i18n" data-en="What do you need?">Cosa ti serve?</label><select name="service">{''.join(f'<option>{esc(t)}</option>' for t,_,_,_ in b['products'])}</select>
<label class="i18n" data-en="Details">Dettagli</label><textarea name="details" rows="3" placeholder="Quantità, occasione, preferenze…"></textarea>
<label class="i18n" data-en="Name">Nome</label><input type="text" name="name" placeholder="Il tuo nome">
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form></div>
</div></section>"""

def sec_services(b):
    cards = "".join(f'<div class="card"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d in b['services'])
    steps = "".join(f'<div class="step"><div class="num">{i+1}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i,(t,d) in enumerate(b['steps']))
    opts = "".join(f"<option>{esc(t)}</option>" for t,_ in b['services'])
    return f"""<section class="alt" id="servizi"><div class="wrap">
<div class="kicker i18n" data-en="Services">Servizi</div>
<h2>{esc(b.get('services_title','Cosa facciamo'))}</h2>
<div class="cards">{cards}</div>{stats_sec(b)}
</div></section>
<section><div class="wrap">
<div class="kicker i18n" data-en="How it works">Come funziona</div>
<h2 class="i18n" data-en="From request to finished job">Dalla richiesta al lavoro finito</h2>
<div class="steps">{steps}</div>
</div></section>
<section class="alt" id="prenota"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="Quote">Preventivo</div>
<h2 class="i18n" data-en="Request a quote">Richiedi un preventivo</h2>
<p class="lead i18n" data-en="Tell us what you need: we will call you back with a clear proposal.">Raccontaci cosa ti serve: ti richiamiamo con una proposta chiara.</p></div>
<div class="formcard"><form {form_attrs(b,'f-quote')} onsubmit="event.preventDefault();sendForm('f-quote','quote')">
<label class="i18n" data-en="Type of job">Tipo di lavoro</label><select name="service">{opts}</select>
<label class="i18n" data-en="Details">Dettagli</label><textarea name="details" rows="3" placeholder="Dove, cosa, urgenze…"></textarea>
<label class="i18n" data-en="Name">Nome</label><input type="text" name="name" placeholder="Il tuo nome">
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form></div>
</div></section>"""

def sec_boats(b):
    cards = "".join(f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="meta">{esc(m)}</p></div></div>' for t,d,k,m in b['boats'])
    near = "".join(f'<div class="card"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d in b.get('nearby',[]))
    opts = "".join(f"<option>{esc(t)}</option>" for t,_,_,_ in b['boats'])
    return f"""<section class="alt" id="barche"><div class="wrap">
<div class="kicker i18n" data-en="Fleet">La flotta</div>
<h2>{esc(b.get('boats_title','Le nostre barche'))}</h2>
<div class="cards">{cards}</div>
<p class="note i18n" data-en="Demo fleet: boats and rates will be finalised with the owner.">Flotta dimostrativa: barche e tariffe saranno concordate con il titolare.</p>
{stats_sec(b)}
</div></section>
<section><div class="wrap">
<div class="kicker i18n" data-en="Itineraries">Itinerari</div>
<h2 class="i18n" data-en="Where to go by boat">Dove andare in barca</h2>
<div class="cards">{near}</div>
</div></section>
<section class="alt" id="prenota"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="Book">Prenota</div>
<h2 class="i18n" data-en="Book your boat">Prenota la tua barca</h2>
<p class="lead i18n" data-en="Pick boat, day and duration: we confirm availability right away.">Scegli barca, giorno e durata: ti confermiamo subito la disponibilità.</p></div>
<div class="formcard"><form {form_attrs(b,'f-boat')} onsubmit="event.preventDefault();sendForm('f-boat','boat')">
<label class="i18n" data-en="Boat / service">Barca / servizio</label><select name="service">{opts}</select>
<div class="row"><div><label class="i18n" data-en="Day">Giorno</label><input type="date" name="day"></div>
<div><label class="i18n" data-en="Duration">Durata</label><select name="dur"><option>2 ore</option><option>Mezza giornata</option><option>Giornata intera</option></select></div></div>
<label class="i18n" data-en="People">Persone</label><select name="guests"><option>2</option><option>3</option><option>4</option><option>5</option><option>6+</option></select>
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form></div>
</div></section>"""

SECTIONS = {"trattoria":sec_trattoria,"stay":sec_stay,"beauty":sec_beauty,"shop":sec_shop,"services":sec_services,"boats":sec_boats}
NAV = {
 "trattoria":[("chi-siamo","Chi siamo","About"),("menu","Menu","Menu"),("prenota","Prenota","Book"),("contatti","Contatti","Contact")],
 "stay":[("chi-siamo","Chi siamo","About"),("camere","Soggiorno","Stay"),("prenota","Prenota","Book"),("contatti","Contatti","Contact")],
 "beauty":[("chi-siamo","Chi siamo","About"),("servizi","Servizi","Services"),("prenota","Appuntamenti","Book"),("contatti","Contatti","Contact")],
 "shop":[("chi-siamo","Chi siamo","About"),("prodotti","Prodotti","Products"),("prenota","Ordina","Order"),("contatti","Contatti","Contact")],
 "services":[("chi-siamo","Chi siamo","About"),("servizi","Servizi","Services"),("prenota","Preventivo","Quote"),("contatti","Contatti","Contact")],
 "boats":[("chi-siamo","Chi siamo","About"),("barche","Barche","Boats"),("prenota","Prenota","Book"),("contatti","Contatti","Contact")],
}

def site_html(b):
    fh, fb = FONTS[b.get('font',0)]
    p,a,bg = b['palette']
    ld = {"@context":"https://schema.org","@type":"LocalBusiness","name":b['name'],"description":b['tag'],"telephone":b['phone'],"address":b['addr']}
    if b.get('email'): ld["email"] = b['email']
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(b['name'])} — {esc(b['cat'])} a {esc(b['zone'])}</title>
<meta name="description" content="{esc(b['tag'])}. {esc(b['addr'])}. Telefono {esc(b['phone'])}.">
<meta property="og:title" content="{esc(b['name'])} — {esc(b['zone'])}">
<meta property="og:description" content="{esc(b['tag'])}">
<meta property="og:image" content="{img(b['img'],1200)}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{font_url((fh,fb))}" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>:root{{--p:{p};--a:{a};--bg:{bg};--fh:'{fh}',Georgia,serif;--fb:'{fb}',system-ui,sans-serif}}{CSS}</style>
</head>
<body>
<div class="ribbon">✨ <b>Anteprima gratuita</b> preparata da Mattia per {esc(b['name'])} — contenuti e foto da confermare con il titolare</div>
{header(b, NAV[b['arch']])}
{hero(b)}
{marquee(b)}
{about_sec(b)}
{SECTIONS[b['arch']](b)}
{gallery_sec(b)}
{faq_sec(b)}
{contact_sec(b)}
{footer(b)}
</body>
</html>
"""

B = [
dict(slug="sapori-in-centro",name="Sapori in Centro",cat="Ristorante · Pizzeria · Bar",zone="Porlezza",
 addr="Via Giuseppe Garibaldi 49, 22018 Porlezza (CO)",phone="+39 0344 040453",tel="390344040453",email=None,
 palette=("#7A1F1F","#E0A458","#FBF3E9"),font=0,hero="full",img="pizza2",img2="ristorante",arch="trattoria",
 tag="Pizza, cucina e aperitivo nel cuore di Porlezza",tag_en="Pizza, kitchen and aperitivo in the heart of Porlezza",cta="Prenota un tavolo",
 badges=["Menu online","Asporto","Centro di Porlezza"],marquee=["Pizza","Cucina italiana","Aperitivo","Asporto","Porlezza"],
 about_title="Il sapore del centro",about="In Via Garibaldi, nel pieno centro di Porlezza, Sapori in Centro è il locale dove la giornata scorre tra caffè, pranzo, pizza e aperitivo. Centinaia di recensioni raccontano un posto semplice e curato, a due passi dal lago di Lugano.",
 about2="Con questo sito il menu si legge dal telefono, gli orari sono sempre aggiornati e il tavolo si prenota in un tocco: niente più ricerche tra social e portali.",
 menu_intro="Pizza e cucina italiana, con proposte che seguono la stagione.",
 menu=[("Pizze",[("Margherita","Pomodoro, mozzarella e basilico fresco."),("Diavola","Salame piccante e mozzarella."),("Capricciosa","Prosciutto, funghi, carciofi e olive.")]),
       ("Cucina",[("Primi del giorno","Pasta fresca e ricette della casa."),("Secondi","Carne e pesce secondo mercato."),("Insalate e piatti leggeri","Per una pausa veloce in centro.")]),
       ("Bar e aperitivo",[("Aperitivo della casa","Spritz e stuzzichini."),("Caffetteria","Espresso e cappuccino tutto il giorno."),("Dolci","Dessert e gelati.")])],
 cards=[("In centro, sul serio","Via Garibaldi: ci arrivi a piedi da tutto il paese.","caffe2"),("Pizza e cucina","Due anime, un'unica tavola: scegli tu ogni volta.","pizza"),("Asporto rapido","Ordina, passa, ritira: la pizza è pronta quando arrivi.","caffe")],
 why_title="Perché fermarsi da noi",stats=[("698+","recensioni online"),("Centro","di Porlezza"),("Tutto il giorno","bar, cucina, pizza")],
 gallery=["pizza","ristorante","caffe2"],
 faq=[("Posso prenotare un tavolo?","Sì: usa il modulo qui sopra o chiamaci, ti confermiamo subito."),("Fate asporto?","Sì, pizza e cucina da portare via: ordina per telefono."),("Dove parcheggio?","Nei dintorni del centro ci sono parcheggi pubblici: chiamaci e ti indichiamo il più comodo.")]),

dict(slug="crotto-campo",name="Crotto Campo",cat="Ristorante · Pizzeria",zone="Valsolda · Loggio",
 addr="Via dei Dossi 6, 22010 Valsolda (CO)",phone="+39 0344 1813323",tel="3903441813323",email="crottocampo25@gmail.com",
 palette=("#2F5233","#D9B166","#F2F5EC"),font=3,hero="split",img="terrazza",img2="pasta2",arch="trattoria",
 tag="Il crotto rinnovato, tra bosco e lago di Lugano",tag_en="The renewed crotto, between woods and Lake Lugano",cta="Prenota un tavolo",
 badges=["Rinnovato 2025","Terrazza nel verde","Valsolda"],marquee=["Crotto","Cucina di valle","Pizza","Terrazza","Loggio"],
 about_title="Un crotto, una nuova storia",about="A Loggio, in Valsolda, il Crotto Campo ha riaperto rinnovato nel 2025: la freschezza del crotto, il verde intorno e una cucina che guarda al territorio. È il posto per rallentare, tra una passeggiata e un pranzo in terrazza.",
 about2="Questo sito racconta la nuova gestione e mette menu e prenotazioni a portata di telefono, per escursionisti e buongustai.",
 menu_intro="Cucina del territorio e pizza, con menu stagionale.",
 menu=[("Dalla cucina",[("Antipasti di valle","Salumi e formaggi locali."),("Primi stagionali","Pasta e risotti secondo stagione."),("Secondi della casa","Carne e proposte del giorno.")]),
       ("Pizza",[("Margherita","La classica, con ingredienti scelti."),("Speciali del Crotto","Le pizze firmate dalla casa."),("Focacce","Semplici e profumate.")]),
       ("Dolci",[("Dolci della casa","Preparati in cucina."),("Gelati","Per chiudere in freschezza."),("Caffè e amari","Il finale giusto.")])],
 cards=[("Rinnovato nel 2025","Ambienti nuovi, stessa anima da crotto.","cena"),("Nel verde","Terrazza e bosco: fresco anche d'estate.","lago_montagne"),("Per escursionisti","Sosta golosa tra i sentieri della Valsolda.","fattoria")],
 why_title="Il piacere del crotto",stats=[("2025","locale rinnovato"),("Valsolda","tra bosco e lago"),("Menu","stagionale")],
 gallery=["terrazza","pasta","lago_tramonto"],
 faq=[("Come arrivo a Loggio?","Da Porlezza segui per la Valsolda: la mappa qui sotto ti porta da noi."),("Posso prenotare per un gruppo?","Certo: scrivici dal modulo e organizziamo."),("Avete posti all'aperto?","Sì, la terrazza nel verde è il nostro punto forte.")]),

dict(slug="de-gusta",name="De Gusta",cat="Ristorante · Bar",zone="Carlazzo",
 addr="Via V Alpini 59/C, 22010 Carlazzo (CO)",phone="+39 0344 460074",tel="390344460074",email="pegasopub@live.it",
 palette=("#8C5A2B","#2E4057","#FAF4EA"),font=2,hero="full",img="caffe",img2="burger",arch="trattoria",
 tag="Dalla colazione all'aperitivo, tutto il giorno",tag_en="From breakfast to aperitivo, all day long",cta="Prenota",
 badges=["Colazione","Pranzo","Aperitivo"],marquee=["Colazione","Pranzo","Aperitivo","Eventi","Carlazzo"],
 about_title="Un locale, tre momenti",about="A Carlazzo, sulla strada tra Porlezza e Menaggio, De Gusta accompagna tutta la giornata: la colazione del mattino, la pausa pranzo e l'aperitivo della sera, in un ambiente giovane e curato.",
 about2="Il sito raccoglie menu e orari in un unico posto e si collega ai canali social del locale, dove le serate si raccontano in diretta.",
 menu_intro="Tre momenti, tre menu: scegli il tuo.",
 menu=[("Colazione",[("Caffetteria","Espresso, cappuccino e specialità."),("Dolci","Brioches e torte del giorno."),("Colazione salata","Per chi parte con energia.")]),
       ("Pranzo",[("Piatti del giorno","Proposte fresche ogni giorno."),("Panini e piadine","Veloci e gustosi."),("Insalate","Leggere e complete.")]),
       ("Aperitivo",[("Taglieri","Salumi e formaggi da condividere."),("Drink","Classici e proposte della casa."),("Serate","Eventi e musica: seguici sui social.")])],
 cards=[("Tutto il giorno","Dalle prime ore all'aperitivo serale.","caffe2"),("Sulla Porlezza–Menaggio","La sosta giusta tra i due laghi.","lago_paese"),("Social e serate","Eventi e novità anche su Instagram.","cena")],
 why_title="Il tuo momento, tutto il giorno",stats=[("3 momenti","colazione · pranzo · aperitivo"),("Carlazzo","tra due laghi"),("Eventi","serate e social")],
 gallery=["caffe","burger","cena"],
 faq=[("A che ora aprite?","Gli orari aggiornati sono in pagina contatti: chiamaci per conferma."),("Posso prenotare per un gruppo?","Sì, scrivici dal modulo qui sopra."),("Fate serate a tema?","Sì: le annunciamo sui social e in locale.")]),

dict(slug="armony-by-genny",name="Armony by Genny",cat="Estetica · Benessere",zone="Porlezza",
 addr="Via Ceresio 48, 22018 Porlezza (CO)",phone="+39 0344 72337",tel="39034472337",email=None,
 palette=("#9B6B8A","#E8CFC0","#FBF4F1"),font=4,hero="split",img="spa",img2="spa2",arch="beauty",
 tag="Nuovo nome, stessa cura: il tuo benessere a Porlezza",tag_en="New name, same care: your wellbeing in Porlezza",cta="Prenota un appuntamento",
 badges=["Nuovo rebranding 2026","Trattamenti specialistici","Porlezza"],marquee=["Benessere","Viso","Corpo","Consulenza","Armony"],
 about_title="Una nuova armonia",about="Armony by Genny è il nuovo volto dell'estetica a Porlezza: un nome nuovo per una cura che continua, tra trattamenti specialistici e consulenza personalizzata. Un ambiente pensato per farti sentire bene, dal primo appuntamento.",
 about2="Con il sito, servizi e prenotazioni sono semplici e trasparenti: scegli il trattamento, proponi un giorno, pensiamo noi a confermarti l'orario.",
 services_title="Trattamenti e percorsi",
 services=[("Trattamenti viso","Pulizia profonda, idratazione e percorsi anti-età su misura."),("Trattamenti corpo","Rimodellamento, drenaggio e benessere totale."),("Epilazione","Tecniche delicate per una pelle liscia a lungo."),("Manicure e pedicure","Cura completa di mani e piedi."),("Consulenza personalizzata","Analisi e percorso costruito insieme a te.")],
 cards=[("Specializzazione","Trattamenti mirati, non pacchetti generici.","beauty"),("Consulenza vera","Ogni percorso nasce da una chiacchierata.","spa2"),("Nel cuore di Porlezza","Via Ceresio, facile da raggiungere.","lago_paese")],
 why_title="Il benessere su misura",stats=[("2026","nuovo rebranding"),("Su misura","percorsi personalizzati"),("Porlezza","Via Ceresio")],
 gallery=["spa","beauty","spa2"],
 faq=[("Come prenoto?","Dal modulo qui sopra o per telefono: ti confermiamo l'orario."),("Fate consulenze gratuite?","La prima chiacchierata serve a capire insieme il percorso giusto: chiamaci."),("Dove siete?","In Via Ceresio a Porlezza: la mappa è in fondo alla pagina.")]),

dict(slug="raimondo-hair-diffusion",name="Raimondo Hair Diffusion",cat="Parrucchiere",zone="Porlezza",
 addr="Via Ceresio 45, 22018 Porlezza (CO)",phone="+39 0344 71222",tel="39034471222",email=None,
 palette=("#1F2A37","#C9A227","#F4F1EA"),font=7,hero="full",img="salone",img2="salone2",arch="beauty",
 tag="Il tuo salone a Porlezza: taglio, colore, stile",tag_en="Your salon in Porlezza: cut, colour, style",cta="Prenota un appuntamento",
 badges=["Taglio","Colore","Styling"],marquee=["Taglio","Colore","Schiariture","Styling","Porlezza"],
 about_title="Capelli curati, stile tuo",about="Raimondo Hair Diffusion è il salone di Porlezza per chi cerca un taglio curato e un colore fatto bene, con la consulenza prima di iniziare. Un ambiente professionale dove sentirsi ascoltati.",
 about2="Questo sito mostra servizi e lavori e permette di prenotare in pochi secondi, senza telefonate a vuoto.",
 services_title="Servizi del salone",
 services=[("Taglio donna","Consulenza, taglio e piega su misura."),("Taglio uomo","Precisione e cura del dettaglio."),("Colore","Colore pieno, riflessi e copertura."),("Schiariture","Balayage e tecniche di luce."),("Trattamenti","Ricostruzione e cura per capelli sani."),("Acconciature","Per cerimonie e occasioni speciali.")],
 cards=[("Consulenza prima","Ascoltiamo prima di tagliare.","salone2"),("Colore su misura","Tonalità scelte sul tuo viso e stile.","beauty"),("Prenota facile","Un messaggio e l'appuntamento è fissato.","caffe2")],
 why_title="Perché sceglierci",stats=[("Porlezza","Via Ceresio"),("Listino","chiaro e online"),("Cerimonie","acconciature su misura")],
 gallery=["salone","salone2","beauty"],
 faq=[("Serve prenotare?","Consigliato: dal modulo qui sopra fissi giorno e servizio."),("Fate acconciature per cerimonie?","Sì, su appuntamento: raccontaci l'occasione."),("Posso chiedere un consiglio sul colore?","Certo: la consulenza fa parte del servizio.")]),

dict(slug="bar-trattoria-la-cusinese",name="Bar Trattoria La Cusinese",cat="Trattoria · Pizzeria",zone="Cusino · Val Cavargna",
 addr="Piazza S. Giovanni 3, 22010 Cusino (CO)",phone="+39 0344 66411",tel="39034466411",email=None,
 palette=("#6B3E26","#D9B166","#FAF3E7"),font=6,hero="full",img="zuppa",img2="ristorante",arch="trattoria",
 tag="Dal 1987, i sapori veri della Val Cavargna",tag_en="Since 1987, the true flavours of Val Cavargna",cta="Prenota un tavolo",
 badges=["Dal 1987","Menu tipici","Val Cavargna"],marquee=["Dal 1987","Cucina di valle","Menu del venerdì","Pizza","Cusino"],
 about_title="La valle in tavola",about="Dal 1987 La Cusinese porta in tavola la cucina della Val Cavargna: menu tipici su prenotazione, il tradizionale menu del venerdì e l'accoglienza di un bar-trattoria di paese. Un punto di sosta per escursionisti, gruppi e famiglie.",
 about2="Il sito rende visibili menu e appuntamenti della settimana a chi sale in valle per sentieri, feste e pranzi in compagnia.",
 menu_intro="La tradizione di valle, con il menu del venerdì.",
 menu=[("Menu tipici su prenotazione",[("Polenta e brasato","Il piatto simbolo della valle."),("Primi della tradizione","Ricette di casa, come una volta."),("Dolci casalinghi","Semplici e genuini.")]),
       ("Menu del venerdì",[("Il piatto del venerdì","Ogni settimana una proposta diversa."),("Contorni di stagione","Verdure e sapori del territorio."),("Vino della casa","Da abbinare senza pensieri.")]),
       ("Pizza e bar",[("Pizza","Anche da asporto."),("Bar","Caffè e aperitivi di paese."),("Gruppi","Pranzi per comitive su prenotazione.")])],
 cards=[("Dal 1987","Quasi quarant'anni di tavola in valle.","ristorante"),("Menu del venerdì","L'appuntamento fisso della settimana.","zuppa"),("Per escursionisti","Sosta tra i sentieri della Val Cavargna.","lago_montagne")],
 why_title="Genuino, come la valle",stats=[("1987","anno di nascita"),("Venerdì","menu tradizionale"),("Gruppi","su prenotazione")],
 gallery=["zuppa","ristorante","lago_montagne"],
 faq=[("Il menu tipico va prenotato?","Sì: chiamaci qualche giorno prima e lo prepariamo per te."),("Accettate gruppi?","Certo: per comitive e feste organizziamo insieme il menu."),("Dove siete?","In Piazza S. Giovanni a Cusino: la mappa è in fondo alla pagina.")]),

dict(slug="campeggio-san-rocco",name="Campeggio San Rocco",cat="Campeggio",zone="Valsolda · Dasio",
 addr="Via Leonardo da Vinci 10, 22010 Valsolda (CO)",phone="+39 0344 68500",tel="39034468500",email="campeggiosanrocco@yahoo.com",
 palette=("#1E6B52","#E8C872","#EEF5EE"),font=5,hero="full",img="campeggio",img2="campeggio2",arch="stay",
 tag="Vacanze in tenda e camper sul lago di Lugano",tag_en="Tent and camper holidays on Lake Lugano",cta="Richiedi disponibilità",
 badges=["Piazzole tende e camper","Vicino al lago","Valsolda"],marquee=["Tende","Camper","Lago di Lugano","Natura","Valsolda"],
 about_title="La vacanza semplice, sul lago",about="A Dasio, in Valsolda, il Campeggio San Rocco accoglie tende e camper a due passi dal lago di Lugano: verde, tranquillità e i borghi del Ceresio da scoprire. La vacanza essenziale, come piace a chi ama la natura.",
 about2="La nuova versione del sito mostra piazzole, servizi e prezzi in modo chiaro, con richiesta di disponibilità diretta e versioni per gli ospiti stranieri.",
 rooms_title="Piazzole e servizi",
 rooms=[("Piazzole tenda","Spazi nel verde per tende di ogni misura.","campeggio2","Ombreggiate · vicine ai servizi"),
        ("Piazzole camper e roulotte","Accesso comodo e spazio per vivere all'aperto.","campeggio","Camper e roulotte"),
        ("Servizi del campeggio","Bagni, docce e servizi essenziali per un soggiorno sereno.","lago_tramonto","Servizi inclusi")],
 amenities=["Vicino al lago","Piazzole ombreggiate","Bagni e docce","Accettano animali (da confermare)","Parcheggio"],
 nearby=[("Lago di Lugano","Bagno e passeggiate a pochi minuti."),("Borghi della Valsolda","San Mamete, Cressogno e Villa Fogazzaro."),("Porlezza","Servizi, negozi e lungolago a breve distanza.")],
 stats=[("Lago di Lugano","a due passi"),("Tende e camper","piazzole nel verde"),("Diretto","niente portali")],
 gallery=["campeggio","campeggio2","lago_tramonto"],
 faq=[("Posso prenotare una piazzola?","Sì: usa il modulo qui sopra e ti confermiamo la disponibilità."),("Quanto dista il lago?","Pochi minuti: il campeggio è a Dasio, vicino alla riva."),("Accettate camper grandi?","Scrivici le misure del mezzo e ti indichiamo la piazzola giusta.")]),

dict(slug="sied-srl",name="Sied S.r.l.",cat="Elettricista · Domotica",zone="Porlezza · Carlazzo",
 addr="Via delle Noci 29, 22018 Porlezza (CO)",phone="0344 71122",tel="39034471122",email="info@siedsrl.net",
 palette=("#0B3C5D","#F2B705","#EEF3F7"),font=5,hero="split",img="elettricista",img2="elettrico2",arch="services",
 tag="Impianti elettrici e domotica tra Porlezza e Menaggio",tag_en="Electrical systems and home automation between Porlezza and Menaggio",cta="Richiedi un preventivo",
 badges=["Impianti a norma","Domotica","Preventivi rapidi"],marquee=["Impianti elettrici","Domotica","Manutenzione","Preventivi","Porlezza – Menaggio"],
 about_title="L'energia, fatta bene",about="Sied S.r.l. realizza e manutiene impianti elettrici civili e industriali tra Porlezza, Menaggio e le valli, con soluzioni di domotica per case e attività. Lavoro a norma, preventivi chiari e assistenza nel tempo.",
 about2="Il nuovo sito presenta servizi e zona servita in modo professionale e permette di richiedere un preventivo online in un minuto.",
 services_title="I nostri servizi",
 services=[("Impianti elettrici","Nuovi impianti e adeguamenti a norma per case, negozi e aziende."),("Domotica","Luci, clima e sicurezza controllati dal telefono."),("Quadri e distribuzione","Quadri elettrici, linee e protezioni a regola d'arte."),("Manutenzione e assistenza","Verifiche periodiche e interventi programmati."),("Illuminazione","Progettazione e installazione per interni ed esterni.")],
 steps=[("Richiesta","Ci racconti il lavoro dal modulo o per telefono."),("Sopralluogo e preventivo","Valutiamo sul posto e ti diamo un prezzo chiaro."),("Lavoro e collaudo","Installazione a norma, collaudo e assistenza.")],
 stats=[("Zona","Porlezza–Menaggio e valli"),("A norma","impianti certificati"),("Rapidi","preventivo online")],
 gallery=["elettricista","elettrico2","caffe2"],
 faq=[("Fate preventivi gratuiti?","Sì: raccontaci il lavoro e ti richiamiamo con una proposta."),("Intervenite anche fuori Porlezza?","Lavoriamo tra Porlezza, Menaggio, Carlazzo e le valli vicine."),("Fate manutenzione programmata?","Sì, per privati e attività: chiedici un piano su misura.")]),

dict(slug="trattoria-della-vigna",name="Trattoria della Vigna",cat="Ristorante lombardo",zone="Porlezza · Begna",
 addr="Via Al Portico 3, 22018 Porlezza (CO)",phone="0344 61184",tel="39034461184",email=None,
 palette=("#5C374C","#D9B166","#FAF1E8"),font=1,hero="full",img="vino",img2="pasta",arch="trattoria",
 tag="Cucina lombarda di tradizione a Begna",tag_en="Traditional Lombard cuisine in Begna",cta="Prenota un tavolo",
 badges=["Cucina lombarda","900+ recensioni","Begna"],marquee=["Cucina lombarda","Tradizione","Vini","Begna","Porlezza"],
 about_title="La tradizione ha un indirizzo",about="A Begna, frazione di Porlezza, la Trattoria della Vigna è un'istituzione della cucina lombarda: piatti della tradizione, ambiente familiare e centinaia di recensioni che ne raccontano la qualità.",
 about2="Questo sito porta finalmente online menu, orari e prenotazioni, anche per gli ospiti svizzeri e stranieri che salgono dal lago.",
 menu_intro="I classici lombardi, con menu che segue le stagioni.",
 menu=[("Antipasti",[("Tagliere lombardo","Salumi e formaggi del territorio."),("Antipasti della casa","Secondo stagione e mercato.")]),
       ("Primi e secondi",[("Primi della tradizione","Pasta e risotti come una volta."),("Brasato e secondi","Carni e piatti di sostanza."),("Contorni","Verdure e polenta.")]),
       ("Dolci e vini",[("Dolci casalinghi","Il finale dolce della casa."),("Vini","Selezione lombarda e nazionale.")])],
 cards=[("900+ recensioni","La qualità raccontata dai clienti.","cena"),("Cucina lombarda","Ricette di tradizione, senza scorciatoie.","pasta2"),("A Begna","La quiete della frazione, a due passi da Porlezza.","vigna")],
 why_title="Perché tornare",stats=[("900+","valutazioni Google"),("Begna","frazione di Porlezza"),("Tradizione","cucina lombarda")],
 gallery=["vino","pasta","cena"],
 faq=[("È consigliata la prenotazione?","Sì, soprattutto nei fine settimana: usa il modulo o chiamaci."),("Fate menu per gruppi?","Certo: organizziamo insieme il menu per la tua occasione."),("Come arrivo a Begna?","Da Porlezza segui per Begna: la mappa qui sotto ti guida.")]),

dict(slug="il-crotto-del-lago",name="Il Crotto del Lago",cat="Ristorante di pesce",zone="Porlezza · Cima",
 addr="Via Fontanella 3, 22018 Porlezza (CO)",phone="0344 69132",tel="39034469132",email="ilcrottodellago@hotmail.it",
 palette=("#0F4C5C","#E0A458","#EDF4F2"),font=0,hero="full",img="pesce2",img2="terrazza",arch="trattoria",
 tag="Pesce di lago e cucina italiana a Cima",tag_en="Lake fish and Italian cuisine in Cima",cta="Prenota un tavolo",
 badges=["Pesce di lago","Terrazza sul lago","950+ recensioni"],marquee=["Pesce di lago","Terrazza","Cima","Cucina italiana","Lago di Lugano"],
 about_title="Il lago, in tavola",about="A Cima, sul lago di Lugano, Il Crotto del Lago è celebre per il pesce di lago e l'accoglienza familiare: quasi mille recensioni lo raccontano. Dalla terrazza, l'acqua è a un passo dal tavolo.",
 about2="Il sito porta menu e prenotazioni dirette online e si collega ad Alimentari Manzolini, della stessa gestione: due indirizzi, una sola famiglia.",
 menu_intro="Pesce del Ceresio e classici italiani.",
 menu=[("Pesce di lago",[("Specialità del Ceresio","Pesce fresco secondo pescato."),("Antipasti di lago","Per iniziare con il sapore del lago."),("Fritture e grigliate","Le proposte della casa.")]),
       ("Cucina italiana",[("Primi","Pasta e risotti di stagione."),("Secondi di terra","Per chi preferisce la carne."),("Contorni","Verdure e patate.")]),
       ("Dolci",[("Dolci della casa","Preparati in cucina."),("Gelati e caffè","Il finale leggero.")])],
 cards=[("Pesce fresco","Il pescato del lago, ogni giorno.","pesce"),("Terrazza sull'acqua","Pranzo e cena guardando il lago.","lago_tramonto"),("Con Manzolini","Stessa gestione dell'alimentari dal 1930.","formaggi")],
 why_title="Il Crotto che tutti conoscono",stats=[("950+","valutazioni Google"),("Cima","sul lago di Lugano"),("Dal 1930","con Alimentari Manzolini")],
 gallery=["pesce2","terrazza","lago_tramonto"],
 faq=[("Posso prenotare un tavolo in terrazza?","Sì: indicalo nella richiesta e faremo il possibile."),("Il pesce è di lago?","Le nostre specialità sono a base di pesce del Ceresio, secondo disponibilità."),("Siete collegati a Manzolini?","Sì, stessa gestione: passa anche in negozio a Porlezza.")]),

dict(slug="agriturismo-patch-of-heaven",name="Agriturismo Patch of Heaven",cat="Agriturismo",zone="Claino con Osteno",
 addr="Via Tremesco, 22010 Claino con Osteno (CO)",phone="339 544 6183",tel="393395446183",email=None,
 palette=("#4A6741","#E8C872","#F3F6EC"),font=6,hero="split",img="agriturismo",img2="fattoria",arch="trattoria",
 tag="Un angolo di paradiso tra lago e montagna",tag_en="A patch of heaven between lake and mountains",cta="Prenota il tuo tavolo",
 badges=["Km 0","Vista lago","Anche a piedi"],marquee=["Agriturismo","Km 0","Vista lago","Natura","Claino con Osteno"],
 about_title="Un pezzetto di paradiso",about="Sopra Claino con Osteno, Patch of Heaven è un agriturismo speciale: cucina lombarda ed emiliana, prodotti a km 0 e una vista sul lago di Lugano che ripaga il viaggio. Si arriva in auto o a piedi, tra i sentieri.",
 about2="Il sito racconta l'esperienza e rende la prenotazione semplice, con indicazioni chiare per raggiungerci.",
 menu_intro="Cucina lombarda ed emiliana, con i prodotti dell'azienda.",
 menu=[("Dall'azienda",[("Antipasti km 0","Salumi, formaggi e verdure dell'orto."),("Primi fatti in casa","Pasta e ricette di famiglia."),("Secondi e contorni","Carni e verdure di stagione.")]),
       ("Dolci",[("Dolci casalinghi","Come una volta."),("Frutta e conserve","I sapori dell'azienda.")]),
       ("Da bere",[("Vini locali","Selezione del territorio."),("Bevande naturali","Succhi e proposte fresche.")])],
 cards=[("Km 0 vero","Dall'orto e dall'azienda alla tavola.","fattoria"),("Vista lago","Un panorama che vale il viaggio.","lago_montagne"),("Anche a piedi","Sentieri e natura fino alla porta.","lago_tramonto")],
 why_title="Perché salire fin qui",stats=[("Km 0","prodotti propri"),("Vista lago","panorama unico"),("Prenota","posti limitati")],
 gallery=["agriturismo","fattoria","lago_montagne"],
 faq=[("La prenotazione è obbligatoria?","Sì: i posti sono limitati, scrivici su WhatsApp."),("Come si arriva?","In auto o a piedi dai sentieri: la mappa qui sotto ti guida."),("Accettate gruppi?","Certo, su prenotazione organizziamo il menu insieme.")]),

dict(slug="ristoro-del-pellegrino",name="Ristoro del Pellegrino",cat="Ristorante",zone="Valsolda · Cressogno",
 addr="Via al Santuario 41/43, 22010 Valsolda (CO)",phone="0344 69022",tel="39034469022",email=None,
 palette=("#37505C","#D9B166","#EFF3F0"),font=3,hero="full",img="terrazza",img2="lago_paese",arch="trattoria",
 tag="Terrazza vista lago tra Santuario e Villa Fogazzaro",tag_en="Lake-view terrace between the Sanctuary and Villa Fogazzaro",cta="Prenota un tavolo",
 badges=["Terrazza vista lago","IT · EN · DE","Valsolda"],marquee=["Terrazza","Vista lago","Santuario della Caravina","Villa Fogazzaro","Valsolda"],
 about_title="Una sosta con vista",about="A Cressogno, il Ristoro del Pellegrino accoglie viaggiatori e pellegrini con una terrazza affacciata sul lago di Lugano, a pochi passi dal Santuario della Caravina e da Villa Fogazzaro, i luoghi del romanzo di Fogazzaro.",
 about2="Il sito multilingue guida ospiti italiani, inglesi e tedeschi a menu, orari e prenotazioni, senza perdersi tra i portali.",
 menu_intro="Cucina del territorio, con vista.",
 menu=[("Cucina",[("Antipasti","Proposte locali per iniziare."),("Primi","Pasta e risotti di stagione."),("Secondi","Carne e pesce di lago.")]),
       ("Terrazza",[("Aperitivo vista lago","Il tramonto sul Ceresio."),("Dolci e caffè","Il finale con calma.")]),
       ("Gruppi",[("Menu per gruppi","Per visite guidate e comitive."),("Sosta pellegrini","Accoglienza per chi visita il Santuario.")])],
 cards=[("Terrazza panoramica","Il lago davanti, le montagne intorno.","lago_tramonto"),("Luoghi letterari","Villa Fogazzaro e Santuario a pochi minuti.","lago_paese"),("Ospiti internazionali","Menu e sito in italiano, inglese e tedesco.","cena")],
 why_title="La sosta del pellegrino moderno",stats=[("Vista lago","terrazza panoramica"),("3 lingue","IT · EN · DE"),("Valsolda","cuore del Ceresio")],
 gallery=["terrazza","lago_paese","lago_tramonto"],
 faq=[("Siete vicino a Villa Fogazzaro?","Sì, a pochi minuti: perfetto prima o dopo la visita."),("Accettate gruppi e tour?","Certo: prenota in anticipo e organizziamo il menu."),("Parlate inglese e tedesco?","Il sito è multilingue e in sala ci capiamo con tutti.")]),

dict(slug="alimentari-manzolini",name="Alimentari Manzolini",cat="Alimentari · Enoteca · Prodotti tipici",zone="Porlezza",
 addr="Via Giuseppe Garibaldi 27, 22018 Porlezza (CO)",phone="0344 61158",tel="39034461158",email=None,
 palette=("#7A3B2E","#E8C872","#FBF3E4"),font=1,hero="split",img="formaggi",img2="formaggi2",arch="shop",
 tag="Dal 1930, i sapori veri di Porlezza",tag_en="Since 1930, the true flavours of Porlezza",cta="Ordina per il ritiro",
 badges=["Dal 1930","Prodotti tipici","Centro di Porlezza"],marquee=["Dal 1930","Salumi","Formaggi","Vini","Prodotti tipici"],
 about_title="Novant'anni di sapori",about="Dal 1930 Alimentari Manzolini porta in tavola i prodotti tipici del territorio: salumi, formaggi, vini e specialità locali nel centro di Porlezza. Un negozio storico, della stessa gestione del Crotto del Lago.",
 about2="La vetrina online mostra il meglio del negozio e permette di ordinare per il ritiro, anche per cesti regalo e occasioni speciali.",
 products_title="Dal banco, con cura",
 chips=["Salumi","Formaggi","Vini","Dolci tipici","Cesti regalo"],
 products=[("Salumi del territorio","Selezione di salumi locali e nazionali.","formaggi2","Tagliati al momento"),
           ("Formaggi","Formaggi di valle e grandi classici.","formaggi","Consigliati dal banco"),
           ("Enoteca","Vini locali e nazionali per ogni occasione.","vino","Per tavola e regalo"),
           ("Cesti regalo","Confezioni su misura per feste e ricorrenze.","caffe2","Su ordinazione")],
 order_title="Ordina e ritira in negozio",order_text="Scrivi cosa ti serve: prepariamo la spesa e la trovi pronta al banco. Per cesti regalo e grandi ordini, meglio qualche giorno di anticipo.",
 stats=[("1930","anno di nascita"),("Centro","di Porlezza"),("Tipici","prodotti del territorio")],
 gallery=["formaggi","formaggi2","vino"],
 faq=[("Posso ordinare per il ritiro?","Sì: usa il modulo o chiamaci, prepariamo noi la spesa."),("Fate cesti regalo?","Certo, su misura: dicci occasione e budget."),("Siete collegati al Crotto del Lago?","Sì, stessa gestione: due indirizzi, una famiglia.")]),

dict(slug="pizzeria-lugano",name="Pizzeria Lugano",cat="Pizzeria · Ristorante",zone="Menaggio",
 addr="Via Como 26, 22017 Menaggio (CO)",phone="+39 0344 31664",tel="39034431664",email=None,
 palette=("#8C2F1B","#E8C872","#FBF2E6"),font=2,hero="full",img="pizza",img2="pizza2",arch="trattoria",
 tag="Pizza e cucina nel centro di Menaggio",tag_en="Pizza and kitchen in the centre of Menaggio",cta="Prenota un tavolo",
 badges=["Centro di Menaggio","Menu IT · EN · DE","Asporto"],marquee=["Pizza","Cucina italiana","Menaggio","Lago di Como","Asporto"],
 about_title="La pizza del centro",about="Nel centro di Menaggio, la Pizzeria Lugano è una tappa fissa per residenti e turisti del lago di Como: pizza, cucina italiana e l'atmosfera vivace di Via Como.",
 about2="Con questo sito il menu si legge in tre lingue e il tavolo si prenota in un tocco, anche dall'estero prima di arrivare.",
 menu_intro="Pizza e cucina italiana, per tutti i gusti.",
 menu=[("Pizze classiche",[("Margherita","Pomodoro, mozzarella, basilico."),("Marinara","Pomodoro, aglio e origano."),("Napoli","Con acciughe e capperi.")]),
       ("Pizze speciali",[("Speciali della casa","Le nostre creazioni stagionali."),("Vegetariane","Verdure fresche di stagione."),("Per i bambini","Formati e gusti su misura.")]),
       ("Cucina",[("Primi italiani","Pasta e risotti."),("Secondi e insalate","Per chi vuole variare."),("Dolci","Tiramisù e dessert.")])],
 cards=[("In centro","Via Como: il cuore di Menaggio.","lago_paese"),("Tre lingue","Menu in italiano, inglese e tedesco.","pizza2"),("Asporto","La pizza da portare sul lungolago.","caffe")],
 why_title="Menaggio, a tavola",stats=[("Centro","di Menaggio"),("3 lingue","IT · EN · DE"),("Lago di Como","a due passi")],
 gallery=["pizza","pizza2","lago_paese"],
 faq=[("Posso prenotare dall'estero?","Sì: il modulo funziona in tre lingue."),("Fate asporto?","Certo: ordina per telefono e ritira in negozio."),("Avete opzioni vegetariane?","Sì, pizze e piatti vegetariani in menu.")]),

dict(slug="ristorante-la-baita",name="Ristorante La Baita",cat="Ristorante tipico",zone="Menaggio · Paullo",
 addr="Via A. Wyatt 60, 22017 Menaggio (CO)",phone="+39 338 7298487",tel="393387298487",email=None,
 palette=("#5B4A2F","#D9B166","#F7F1E3"),font=6,hero="split",img="zuppa",img2="lago_montagne",arch="trattoria",
 tag="Polenta uncia e brasato sopra Menaggio",tag_en="Polenta uncia and braised beef above Menaggio",cta="Prenota un tavolo",
 badges=["Cucina lombarda","Paullo","Vista e quiete"],marquee=["Polenta uncia","Brasato","Cucina lombarda","Paullo","Menaggio"],
 about_title="La baita sopra il lago",about="A Paullo, sulle colline di Menaggio, La Baita serve la cucina lombarda più autentica: polenta uncia, brasato e sapori di montagna, con la calma di un posto fuori dal traffico del lungolago.",
 about2="Il sito spiega come arrivare e rende la prenotazione immediata, per pranzi in famiglia ed eventi in collina.",
 menu_intro="I piatti della tradizione lombarda.",
 menu=[("Specialità",[("Polenta uncia","La nostra firma: polenta, formaggio e burro."),("Brasato","Cotto lentamente, come una volta."),("Primi di montagna","Ricette sostanziose e genuine.")]),
       ("Dalla cucina",[("Antipasti","Salumi e formaggi locali."),("Secondi","Carne e proposte del giorno."),("Contorni","Polenta e verdure.")]),
       ("Dolci",[("Dolci casalinghi","Il finale dolce."),("Vini","Selezione per accompagnare.")])],
 cards=[("Polenta uncia","Il piatto che ci ha resi famosi.","zuppa"),("Fuori dal traffico","La quiete della collina di Paullo.","lago_montagne"),("Eventi in collina","Pranzi di famiglia e ricorrenze.","cena")],
 why_title="Salire vale la pena",stats=[("Paullo","colline di Menaggio"),("Tipico","cucina lombarda"),("Quiete","fuori dal traffico")],
 gallery=["zuppa","lago_montagne","cena"],
 faq=[("Come arrivo a Paullo?","Da Menaggio sali verso Paullo: la mappa qui sotto ti guida, parcheggio vicino."),("Posso organizzare un pranzo di famiglia?","Certo: scrivici e organizziamo menu e spazi."),("La polenta uncia è sempre disponibile?","È la nostra specialità: prenota e la trovi pronta.")]),

dict(slug="la-trattoria-costantin",name="La Trattoria Costantin",cat="Trattoria · Pizzeria",zone="Menaggio",
 addr="Via Carlo Camozzi 16, 22017 Menaggio (CO)",phone="+39 0344 32617",tel="39034432617",email=None,
 palette=("#6E2B2B","#C9A227","#FAF1E4"),font=0,hero="full",img="pasta",img2="ristorante",arch="trattoria",
 tag="Trattoria storica nel cuore di Menaggio",tag_en="Historic trattoria in the heart of Menaggio",cta="Prenota un tavolo",
 badges=["Trattoria storica","Menu online","Centro di Menaggio"],marquee=["Trattoria","Pizza","Cucina italiana","Menaggio","Dal cuore del centro"],
 about_title="Un nome storico",about="La Trattoria Costantin è un nome storico del centro di Menaggio: cucina italiana e pizza in un ambiente accogliente, a pochi passi dal lungolago.",
 about2="Il nuovo sito su dominio proprio sostituisce la vecchia pagina gratuita: menu aggiornabile, prenotazione tavolo online e una presenza all'altezza della storia del locale.",
 menu_intro="Trattoria e pizza, come da tradizione.",
 menu=[("Trattoria",[("Antipasti","Classici italiani per iniziare."),("Primi","Pasta e risotti di stagione."),("Secondi","Carne e pesce secondo mercato.")]),
       ("Pizza",[("Classiche","Margherita e le intramontabili."),("Speciali","Le proposte della casa."),("Asporto","Da portare via, sempre calda.")]),
       ("Dolci",[("Dessert","Dolci della casa."),("Caffè","Il finale italiano.")])],
 cards=[("Storica","Un nome che Menaggio conosce.","ristorante"),("Dominio proprio","Niente più pagine gratuite.","pizza"),("Menu aggiornato","Sempre leggibile dal telefono.","pasta2")],
 why_title="Tradizione, con un sito nuovo",stats=[("Storica","trattoria di Menaggio"),("Online","prenotazione tavolo"),("Centro","Via Camozzi")],
 gallery=["pasta","ristorante","pizza"],
 faq=[("Posso prenotare online?","Sì: dal modulo qui sopra, in pochi secondi."),("Fate pizza da asporto?","Certo: ordina per telefono."),("Siete vicino al lungolago?","Sì, in centro: la mappa è in fondo alla pagina.")]),

dict(slug="hotel-riviera",name="Hotel Riviera",cat="Hotel 3 stelle · Ristorante",zone="Griante · Cadenabbia",
 addr="Via Statale Regina 43, 22011 Griante (CO)",phone="+39 0344 40422",tel="39034440422",email="info@hriviera.com",
 palette=("#0E3A53","#C9A227","#EDF2F5"),font=1,hero="full",img="lago_tramonto",img2="terrazza",arch="stay",
 tag="Fronte lago a Cadenabbia, prenota diretto e risparmia",tag_en="Lakefront in Cadenabbia, book direct and save",cta="Prenota il soggiorno",
 badges=["Fronte lago","Ristorante in hotel","Prenota diretto"],marquee=["Fronte lago","Cadenabbia","Ristorante","Villa Carlotta","Lago di Como"],
 about_title="Il lago, dalla finestra",about="L'Hotel Riviera accoglie gli ospiti fronte lago a Cadenabbia, con ristorante e la comodità del traghetto vicino: Bellagio, Varenna e Villa Carlotta a portata di mano.",
 about2="Il nuovo sito unico sostituisce i due siti datati: prenotazione diretta senza commissioni, offerte per chi prenota qui e contenuti in più lingue per gli ospiti internazionali.",
 rooms_title="Camere e ristorante",
 rooms=[("Camere vista lago","Svegliarsi con il lago di Como davanti agli occhi.","camera2","Vista lago · bagno privato"),
        ("Camere classic","Comode e silenziose, per riposare bene.","camera_bb","Bagno privato · TV"),
        ("Ristorante","Cucina italiana e menu stagionale, in hotel.","terrazza","Pranzo e cena")],
 amenities=["Fronte lago","Ristorante","Colazione","Traghetto vicino","Wi-Fi","Parcheggio (da confermare)"],
 nearby=[("Villa Carlotta","Giardini e museo a pochi minuti."),("Bellagio e Varenna","In traghetto da Cadenabbia."),("Menaggio","Lungolago e centro storico vicini.")],
 stats=[("Fronte lago","a Cadenabbia"),("600+","recensioni"),("Diretto","zero commissioni")],
 gallery=["lago_tramonto","camera2","terrazza"],
 faq=[("Perché prenotare diretto?","Migliori condizioni e contatto diretto con l'hotel, senza intermediari."),("Il traghetto è vicino?","Sì: l'imbarcadero di Cadenabbia è a pochi minuti."),("Avete il ristorante?","Sì, in hotel: cucina italiana e menu stagionale.")]),

dict(slug="bb-a-casa-di-anna",name="B&B A Casa di Anna",cat="Bed & Breakfast",zone="Menaggio",
 addr="Via Luigi Cadorna 9, 22017 Menaggio (CO)",phone="+39 328 0534643",tel="393280534643",email="anna.dellorto@hotmail.it",
 palette=("#7D5BA6","#F2D8CF","#F8F2FA"),font=4,hero="split",img="camera_bb",img2="colazione",arch="stay",
 tag="Accoglienza di casa nel centro di Menaggio",tag_en="Homely welcome in the centre of Menaggio",cta="Richiedi disponibilità",
 badges=["Centro di Menaggio","Colazione inclusa","Prenota diretto"],marquee=["B&B","Menaggio","Colazione","Lago di Como","Accoglienza"],
 about_title="Come a casa, sul lago",about="A Casa di Anna è il B&B centrale di Menaggio dove sentirsi a casa: camere curate, colazione e i consigli di chi il lago lo vive ogni giorno.",
 about2="Il nuovo sito su dominio proprio rende la prenotazione diretta semplice, in italiano e inglese, senza passare dai portali.",
 rooms_title="Camere e colazione",
 rooms=[("Camere accoglienti","Silenzio e comfort nel centro di Menaggio.","camera_bb","Bagno privato"),
        ("Colazione","Prodotti freschi e locali per iniziare la giornata.","colazione","Inclusa nel soggiorno"),
        ("Consigli sul lago","Traghetti, spiagge e passeggiate: chiedici pure.","lago_paese","Accoglienza personale")],
 amenities=["Centro storico","Colazione","Wi-Fi","Traghetti vicini","Consigli locali"],
 nearby=[("Lungolago di Menaggio","Passeggiate e gelati a due passi."),("Traghetti","Bellagio, Varenna e le ville del lago."),("Spiagge e lidi","Bagno nel lago nelle vicinanze.")],
 stats=[("4,9","valutazione ospiti"),("Centro","di Menaggio"),("Diretto","senza portali")],
 gallery=["camera_bb","colazione","lago_paese"],
 faq=[("Come prenoto?","Dal modulo qui sopra: rispondiamo noi con la disponibilità."),("La colazione è inclusa?","Sì, con prodotti freschi e locali."),("Dove parcheggio?","Scrivici prima dell'arrivo e ti indichiamo le soluzioni vicine.")]),

dict(slug="lido-di-lenno",name="Lido di Lenno",cat="Beach club · Ristorante",zone="Tremezzina · Lenno",
 addr="Via Comoedia 19, 22016 Tremezzina (CO)",phone="+39 0344 57093",tel="39034457093",email="info@lidodilenno.com",
 palette=("#0E7C86","#F4D35E","#EAF6F4"),font=2,hero="full",img="spiaggia",img2="spiaggia2",arch="stay",
 tag="Il tuo posto al sole sul Golfo di Venere",tag_en="Your place in the sun on the Gulf of Venus",cta="Prenota lettini o tavolo",
 badges=["Beach club","Ristorante vista lago","Golfo di Venere"],marquee=["Beach club","Golfo di Venere","Lettini","Aperitivo","Lenno"],
 about_title="L'estate sul Golfo di Venere",about="Il Lido di Lenno è il beach club sul Golfo di Venere, uno degli angoli più belli del lago di Como: lettini, bagno nel lago e ristorante con vista, tra Villa del Balbianello e il borgo di Lenno.",
 about2="La nuova versione del sito aggiorna orari e stagione e permette di prenotare lettini e tavoli online, in più lingue, prima ancora di arrivare.",
 rooms_title="Beach club e ristorante",
 rooms=[("Lettini e ombrelloni","Il tuo posto al sole, prenotabile online.","spiaggia2","Prima fila vista lago"),
        ("Ristorante","Pranzo e aperitivo guardando il Golfo di Venere.","terrazza","Cucina e cocktail"),
        ("Eventi privati","Feste ed eventi in una cornice unica.","cena","Su richiesta")],
 amenities=["Beach club","Ristorante","Aperitivo","Docce e spogliatoi","Vista Balbianello"],
 nearby=[("Villa del Balbianello","A pochi minuti, anche a piedi."),("Borgo di Lenno","Passeggiata e gelato sul lungolago."),("Isola Comacina","In barca dal lido.")],
 stats=[("Golfo di Venere","tra i più belli del lago"),("Online","prenota lettini e tavoli"),("Stagione","orari aggiornati")],
 gallery=["spiaggia","spiaggia2","lago_tramonto"],
 faq=[("Posso prenotare i lettini?","Sì: dal modulo qui sopra, ti confermiamo la disponibilità."),("Fate eventi privati?","Certo: raccontaci l'occasione e organizziamo insieme."),("Quando aprite?","La stagione e gli orari aggiornati sono in questa pagina.")]),

dict(slug="nautic-planet",name="Nautic Planet",cat="Noleggio barche · Taxi boat",zone="Menaggio · Tremezzo",
 addr="Viale Benedetto Castelli 9, 22017 Menaggio (CO)",phone="+39 327 1338417",tel="393271338417",email="nauticplanet@gmail.com",
 palette=("#073B4C","#06D6A0","#EAF4F6"),font=5,hero="full",img="barca",img2="barca2",arch="boats",
 tag="Il lago di Como dalla tua barca, dal 2008",tag_en="Lake Como from your boat, since 2008",cta="Prenota la tua barca",
 badges=["Dal 2008","2 basi: Menaggio e Tremezzo","Prenota online"],marquee=["Noleggio barche","Taxi boat","Menaggio","Tremezzo","Lago di Como"],
 about_title="Il lago, al timone",about="Dal 2008 Nautic Planet noleggia barche e offre taxi boat tra Menaggio e Tremezzo: la libertà di scoprire ville, borghi e insenature dall'acqua, con assistenza prima e durante la navigazione.",
 about2="Il nuovo sito mostra barche e prezzi in chiaro, con prenotazione online e acconto: come i migliori concorrenti, ma con la nostra esperienza.",
 boats_title="Scegli la tua barca",
 boats=[("Barche senza patente","Facili da guidare, per esplorare in autonomia dove consentito.","lago_paese","Ideali per coppie e famiglie"),
        ("Barche con patente","Più potenza e spazio per giornate intere sul lago.","barca","Per navigatori esperti"),
        ("Taxi boat e tour","Trasferimenti e tour privati con skipper.","barca2","Ville e borghi dall'acqua")],
 nearby=[("Villa Carlotta e Balbianello","Le ville più famose, viste dal lago."),("Bellagio e Varenna","La traversata classica del centro lago."),("Isola Comacina","Bagno e pranzo sull'isola.")],
 stats=[("2008","anno di nascita"),("2 basi","Menaggio e Tremezzo"),("Online","prenota con acconto")],
 gallery=["barca","barca2","lago_paese"],
 faq=[("Serve la patente nautica?","Per alcune barche no, entro i limiti di legge: ti guidiamo nella scelta."),("Posso prenotare online?","Sì: scegli barca e giorno, confermi con acconto."),("Fate tour con skipper?","Certo: taxi boat e tour privati su richiesta.")]),

dict(slug="giemme",name="Giemme",cat="Boutique abbigliamento",zone="Menaggio",
 addr="Via al Lago 1, 22017 Menaggio (CO)",phone="+39 0344 32925",tel="39034432925",email="nicolettacereghini@gmail.com",
 palette=("#3D348B","#E8C872","#F1EFFA"),font=7,hero="split",img="boutique",img2="vestiti",arch="shop",
 tag="Moda multimarca nel centro storico di Menaggio",tag_en="Multi-brand fashion in Menaggio's historic centre",cta="Prenota in negozio",
 badges=["Multimarca","Centro storico","Nuove collezioni"],marquee=["Moda","Multimarca","Menaggio","Nuove collezioni","Boutique"],
 about_title="La boutique di Via al Lago",about="Giemme è la boutique multimarca di Via al Lago, nel centro storico di Menaggio: collezioni selezionate e consulenza personale, per chi cerca capi di qualità a due passi dal lungolago.",
 about2="La vetrina online mostra le nuove collezioni e permette di prenotare i capi in negozio, anche prima di arrivare a Menaggio.",
 products_title="Le collezioni",
 chips=["Donna","Uomo","Accessori","Novità stagione","Saldi"],
 products=[("Collezione donna","Selezione multimarca per ogni occasione.","vestiti","Novità ogni stagione"),
           ("Collezione uomo","Classici e novità per lui.","boutique","Consulenza in negozio"),
           ("Accessori","Borse e dettagli che completano il look.","caffe2","Da abbinare"),
           ("Prenota in negozio","Metti da parte il tuo capo e passa a provarlo.","lago_paese","Ritiro in boutique")],
 order_title="Prenota il tuo capo",order_text="Hai visto qualcosa che ti piace? Prenotalo dal modulo e passa a provarlo in boutique: lo teniamo da parte per te.",
 stats=[("Centro storico","di Menaggio"),("Multimarca","selezione curata"),("In negozio","prova e ritira")],
 gallery=["boutique","vestiti","lago_paese"],
 faq=[("Posso prenotare un capo?","Sì: dal modulo qui sopra lo teniamo da parte per la prova."),("Dove siete?","In Via al Lago, nel centro storico di Menaggio."),("Fate spedizioni?","Chiamaci: valutiamo insieme la soluzione migliore.")]),
]

HUB_CSS = """
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,sans-serif;color:#232323;background:#f7f5f1;line-height:1.6;overflow-x:hidden}
.wrap{max-width:1120px;margin:0 auto;padding:0 clamp(16px,4vw,28px)}
.hero{background:linear-gradient(160deg,#123524,#1E6B52 60%,#2E8B6E);color:#fff;padding:clamp(2.6rem,8vw,4.5rem) 0}
.hero h1{font-family:Fraunces,Georgia,serif;font-size:clamp(1.9rem,6.5vw,3.2rem);margin:.4rem 0;line-height:1.12}
.zone{text-transform:uppercase;letter-spacing:.16em;font-size:.75rem;color:#F2D492;font-weight:700}
.hero p{max-width:40rem;font-size:1.05rem}
.filters{display:flex;gap:.5rem;flex-wrap:wrap;margin:1.6rem 0 .4rem}
.filters button{border:1px solid #ddd;background:#fff;border-radius:999px;padding:.55rem 1rem;cursor:pointer;font:inherit;font-size:.92rem;min-height:44px}
.filters button.on{background:#123524;color:#fff;border-color:#123524}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:1rem;padding:1.2rem 0 3rem}
.card{background:#fff;border-radius:16px;overflow:hidden;border:1px solid #eee;box-shadow:0 5px 18px rgba(0,0,0,.05);display:flex;flex-direction:column}
.card img{width:100%;aspect-ratio:16/10;object-fit:cover}
.card .b{padding:1rem 1.1rem 1.2rem;display:flex;flex-direction:column;gap:.35rem;flex:1}
.card h2{font-family:Fraunces,Georgia,serif;font-size:1.15rem;margin:0;color:#123524}
.meta{color:#666;font-size:.88rem}
.tagline{color:#444;font-size:.95rem;flex:1}
.card a.btn{margin-top:.6rem;text-align:center;background:#1E6B52;color:#fff;text-decoration:none;padding:.7rem;border-radius:999px;font-weight:600;min-height:48px;display:flex;align-items:center;justify-content:center}
.note{background:#fff;border:1px solid #eee;border-radius:16px;padding:1.2rem 1.4rem;margin-bottom:3rem}
footer{background:#141414;color:#ccc;padding:2rem 0;font-size:.9rem}
"""

HUB_JS = """
const btns=document.querySelectorAll('.filters button');
btns.forEach(b=>b.addEventListener('click',()=>{
 btns.forEach(x=>x.classList.toggle('on',x===b));
 const f=b.dataset.f;
 document.querySelectorAll('.card').forEach(c=>{c.style.display=(f==='all'||c.dataset.zone===f||c.dataset.cat===f)?'':'none';});
}));
"""

def hub_html():
    zones = []
    for b in B:
        z = "Porlezza e Valsolda" if b['zone'].split('·')[0].strip() in ("Porlezza","Valsolda","Cusino","Carlazzo","Claino con Osteno") else "Menaggio e Lago di Como"
        b['_hz'] = z
        if z not in zones: zones.append(z)
    cats = [("trattoria","Ristoranti"),("stay","Dormire e lidi"),("beauty","Beauty"),("shop","Negozi"),("services","Servizi"),("boats","Barche")]
    fbtns = '<button data-f="all" class="on">Tutte (21)</button>' + "".join(f'<button data-f="{z}">{z}</button>' for z in zones) + "".join(f'<button data-f="{c}">{n}</button>' for c,n in cats)
    cards = ""
    for b in B:
        cards += f"""<article class="card" data-zone="{b['_hz']}" data-cat="{b['arch']}">
<img src="{img(b['img'],800)}" alt="{esc(b['name'])}" loading="lazy">
<div class="b"><h2>{esc(b['name'])}</h2>
<div class="meta">{esc(b['cat'])} · {esc(b['zone'])}</div>
<p class="tagline">{esc(b['tag'])}</p>
<a class="btn" href="siti/{b['slug']}/">Apri l'anteprima</a></div></article>"""
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Siti pronti — aziende di Porlezza, Menaggio e dintorni</title>
<meta name="description" content="21 anteprime di siti personalizzati per le aziende di Porlezza, Menaggio, Valsolda e Lago di Como: layout diversi per categoria, prenotazioni dirette, responsive su ogni telefono.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{HUB_CSS}</style>
</head>
<body>
<div class="hero"><div class="wrap">
<div class="zone">Porlezza · Menaggio · Valsolda · Lago di Como</div>
<h1>Siti pronti per le aziende della zona</h1>
<p>21 anteprime personalizzate per le attività con priorità Alta: chi non ha ancora un sito e chi ce l'ha da rifare. Ogni anteprima ha un layout pensato per la sua categoria — menu e prenotazione tavolo per i ristoranti, barra di prenotazione per hotel e B&amp;B, appuntamenti per i saloni, prenotazione barche per il noleggio — ed è responsive su ogni telefono. Contenuti dimostrativi da confermare, contatti reali, foto di repertorio da sostituire con quelle dell'attività.</p>
</div></div>
<div class="wrap">
<div class="filters">{fbtns}</div>
<div class="grid">{cards}</div>
<div class="note"><b>Come usare queste anteprime:</b> apri l'anteprima dell'attività sul telefono e mostrala al titolare, oppure mandagli il link diretto. Ogni pagina è già pronta da personalizzare con foto reali, orari, menu e servizi confermati. I dati completi delle 42 attività analizzate sono in <a href="dati/aziende.csv">dati/aziende.csv</a>.</div>
</div>
<footer><div class="wrap">Anteprime preparate da Mattia (San Nazzaro Val Cavargna) · Foto: Unsplash (da sostituire con foto reali) · Contenuti dimostrativi da confermare con i titolari.</div></footer>
<script>{HUB_JS}</script>
</body>
</html>
"""

def load_rows():
    src = open(os.path.join(SRC, "..", "clienti-siti-web-porlezza-menaggio", "build_excel.py"), encoding="utf-8").read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and node.targets[0].id == "R":
            return ast.literal_eval(node.value)
    raise SystemExit("Lista R non trovata")

def main():
    rows = load_rows()
    alta = [r for r in rows if r[0] == "Alta"]
    assert len(B) == len(alta) == 21, (len(B), len(alta))
    for b in B:
        d = os.path.join(OUT, "siti", b['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(site_html(b))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(hub_html())
    os.makedirs(os.path.join(OUT, "dati"), exist_ok=True)
    header = ["Priorita","Nome","Categoria","Zona","Indirizzo","Telefono","Email","Sito attuale","Stato sito","Evidenza problema","Proposta concreta","Prossimo passo","Contatto alternativo / note"]
    assert all(len(r) == len(header) for r in rows), [len(r) for r in rows]
    buf = io.StringIO(); w = csv.writer(buf); w.writerow(header); w.writerows(rows)
    open(os.path.join(OUT, "dati", "aziende.csv"), "w", encoding="utf-8", newline="").write(buf.getvalue())
    data = [dict(zip(header, r)) for r in rows]
    open(os.path.join(OUT, "dati", "aziende.json"), "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=1))
    print("OK: 21 siti v2 + hub + dati rigenerati")

if __name__ == "__main__":
    main()
