#!/usr/bin/env python3
# v4: strutture di pagina diverse per sito (nav, hero, corpo, footer, larghezza)
import html, json, os, urllib.parse
from build_sites import B, IMG, img, wa_digits, esc
from build_sites3 import (SPEC, BASE, FAM_CSS, DIVIDERS, FONTS3, font_url, JS as JS3,
    stats_html, menu_html, booking_block, gallery_sec, faq_sec, contact_sec, form_attrs, NAV)

OUT = os.path.dirname(os.path.abspath(__file__))

# nav: std|center|min|dark|overlay ; hero: full|split|splitrev|collage|type|form|poster|polaroid|editorial
# width: normal|narrow|wide ; main: std|tabs|accordion|hscroll|zigzag|table|timeline
# footer: std|giant|min ; mbar: std|pill|triple|none
LAY = {
 "sapori-in-centro": dict(nav="center", hero="collage", width="normal", main="tabs", footer="giant", mbar="pill"),
 "crotto-campo": dict(nav="min", hero="splitrev", width="narrow", main="zigzag", footer="std", mbar="std"),
 "de-gusta": dict(nav="std", hero="form", width="wide", main="std", footer="min", mbar="triple"),
 "armony-by-genny": dict(nav="min", hero="type", width="narrow", main="accordion", footer="min", mbar="none"),
 "raimondo-hair-diffusion": dict(nav="dark", hero="full", width="normal", main="table", footer="giant", mbar="std"),
 "bar-trattoria-la-cusinese": dict(nav="center", hero="poster", width="narrow", main="std", footer="std", mbar="pill"),
 "campeggio-san-rocco": dict(nav="std", hero="full", width="wide", main="hscroll", footer="std", mbar="std"),
 "sied-srl": dict(nav="min", hero="split", width="wide", main="std", footer="min", mbar="none"),
 "trattoria-della-vigna": dict(nav="center", hero="editorial", width="narrow", main="std", footer="giant", mbar="pill"),
 "il-crotto-del-lago": dict(nav="std", hero="splitrev", width="normal", main="zigzag", footer="std", mbar="std"),
 "agriturismo-patch-of-heaven": dict(nav="min", hero="collage", width="normal", main="timeline", footer="std", mbar="std"),
 "ristoro-del-pellegrino": dict(nav="std", hero="full", width="narrow", main="timeline", footer="min", mbar="pill"),
 "alimentari-manzolini": dict(nav="center", hero="split", width="normal", main="hscroll", footer="giant", mbar="triple"),
 "pizzeria-lugano": dict(nav="std", hero="poster", width="normal", main="tabs", footer="std", mbar="std"),
 "ristorante-la-baita": dict(nav="min", hero="splitrev", width="narrow", main="std", footer="min", mbar="none"),
 "la-trattoria-costantin": dict(nav="center", hero="editorial", width="narrow", main="timeline", footer="giant", mbar="pill"),
 "hotel-riviera": dict(nav="overlay", hero="form", width="wide", main="std", footer="giant", mbar="std"),
 "bb-a-casa-di-anna": dict(nav="min", hero="polaroid", width="narrow", main="zigzag", footer="min", mbar="pill"),
 "lido-di-lenno": dict(nav="std", hero="full", width="wide", main="hscroll", footer="std", mbar="triple"),
 "nautic-planet": dict(nav="dark", hero="form", width="normal", main="hscroll", footer="std", mbar="std"),
 "giemme": dict(nav="min", hero="type", width="wide", main="std", footer="giant", mbar="none"),
}

STRUCT_CSS = """
/* larghezze */
.w-narrow .wrap{max-width:800px}
.w-wide .wrap{max-width:1320px}
/* nav */
header.nav-center .nav{flex-direction:column;gap:.35rem;padding:.8rem 0 .5rem}
header.nav-center .logo{font-size:1.35rem}
header.nav-center .links{justify-content:center;flex-wrap:wrap}
header.nav-min .links a.nl{display:none}
header.nav-dark{background:#23272E;border-bottom:3px solid var(--a)}
header.nav-dark .logo{color:#F4F1EA}
header.nav-dark .links a.nl{color:#cfc9ba}
header.nav-dark .lang button{background:transparent;color:#F4F1EA;border-color:#4a5058}
header.nav-dark .lang button.on{background:var(--a);color:#23272E;border-color:var(--a)}
header.nav-overlay{position:relative;z-index:60;background:transparent;border-bottom:0;backdrop-filter:none;margin-bottom:-86px}
.hero.formhero .in{padding-top:clamp(8.5rem,16vw,10rem)}
.hero.formhero .badges span{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.45)}
.hero.formhero .bgimg{opacity:.68}
header.nav-overlay .logo{color:#fff;text-shadow:0 1px 8px rgba(0,0,0,.5)}
header.nav-overlay .links a.nl{color:#fff}
header.nav-overlay .lang button{background:rgba(255,255,255,.15);color:#fff;border-color:rgba(255,255,255,.5)}
header.nav-overlay .lang button.on{background:#fff;color:var(--p)}
/* hero collage */
.hero.collage{background:var(--bg);padding:clamp(2.2rem,7vw,3.6rem) 0}
.hero.collage .zone{color:var(--p)}
.hero.collage .grid3{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:.7rem;margin-top:1.4rem}
.hero.collage .grid3 img{width:100%;height:100%;object-fit:cover;aspect-ratio:4/3}
.hero.collage .grid3 img:first-child{aspect-ratio:auto;min-height:100%}
@media(max-width:760px){.hero.collage .grid3{grid-template-columns:1fr 1fr}.hero.collage .grid3 img:first-child{grid-column:1/-1;aspect-ratio:16/9}}
/* hero type */
.hero.type{background:#fff;padding:clamp(3rem,10vw,5.5rem) 0 0}
.hero.type .zone{color:var(--a)}
.hero.type h1{font-size:clamp(2.6rem,11vw,5rem);max-width:14ch}
.hero.type .strip{margin-top:2rem}
.hero.type .strip img{width:100%;aspect-ratio:21/7;object-fit:cover}
@media(max-width:760px){.hero.type .strip img{aspect-ratio:16/10}}
/* hero splitrev */
.hero.splitrev{background:var(--bg)}
.hero.splitrev .in{display:grid;grid-template-columns:.95fr 1.05fr;gap:clamp(1.2rem,4vw,3rem);align-items:center;padding:clamp(2.6rem,8vw,4.5rem) 0}
.hero.splitrev .zone{color:var(--p)}
.hero.splitrev .ph{box-shadow:0 18px 44px rgba(60,45,20,.2)}
.hero.splitrev .ph img{border-radius:999px 999px 18px 18px}
@media(max-width:760px){.hero.splitrev .in{grid-template-columns:1fr}}
/* hero form */
.hero.formhero{position:relative;color:#fff;background:#141414}
.hero.formhero .bgimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.5}
.hero.formhero::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(16,13,8,.72),rgba(16,13,8,.3) 60%,rgba(16,13,8,.5))}
.hero.formhero .in{position:relative;z-index:1;display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(1.4rem,4vw,3rem);align-items:center;padding:clamp(8.5rem,16vw,10rem) 0 clamp(3.4rem,10vw,5.5rem)}
.hero.formhero .zone{color:#EED9A8}
.hero.formhero .formcard{color:var(--ink)}
@media(max-width:820px){.hero.formhero .in{grid-template-columns:1fr}}
/* tabs */
.tabs{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:1.3rem}
.tabs button{border:1.5px solid var(--p);background:#fff;color:var(--p);border-radius:999px;padding:.55rem 1.05rem;cursor:pointer;font:inherit;font-weight:600;min-height:44px}
.tabs button.on{background:var(--p);color:#fff}
.tabpanel{display:none;margin-top:1.2rem}
.tabpanel.on{display:block}
/* accordion */
.acc details{background:#fff;border:1px solid #eee5d5;margin-top:.7rem}
.acc summary{cursor:pointer;padding:1rem 1.2rem;display:flex;align-items:center;gap:1rem;min-height:56px;list-style:none}
.acc summary::-webkit-details-marker{display:none}
.acc .n{font-family:var(--fh);font-size:1.4rem;color:var(--a);min-width:2ch}
.acc summary b{font-family:var(--fh);font-size:1.15rem;color:var(--p)}
.acc .body{padding:0 1.2rem 1.2rem 3.4rem;color:#57534c}
/* hscroll */
.hscroll{display:flex;gap:1rem;overflow-x:auto;scroll-snap-type:x mandatory;padding:.4rem .1rem 1rem;margin-top:1.4rem;-webkit-overflow-scrolling:touch}
.hscroll>*{flex:0 0 min(300px,82vw);scroll-snap-align:start}
.hscroll .card,.hscroll .ticket,.hscroll .tagcard{height:100%}
/* zigzag */
.zig{display:grid;gap:clamp(1.4rem,4vw,2.6rem);margin-top:1.6rem}
.zig .row{display:grid;grid-template-columns:1fr 1fr;gap:clamp(1.2rem,4vw,2.6rem);align-items:center}
.zig .row:nth-child(even) .ph{order:2}
.zig .ph img{width:100%;aspect-ratio:4/3;object-fit:cover}
@media(max-width:760px){.zig .row{grid-template-columns:1fr}.zig .row:nth-child(even) .ph{order:0}}
/* table */
.pricetable{width:100%;border-collapse:collapse;margin-top:1.4rem;background:#fff;table-layout:fixed}
.pricetable td{padding:.85rem .6rem;border-bottom:1px solid #eee5d5;vertical-align:top;word-wrap:break-word}
.pricetable td:first-child{font-weight:600;color:var(--p);width:30%}
.pricetable td:last-child{text-align:right;color:#6b665c;width:24%}
@media(max-width:560px){.pricetable td{padding:.7rem .4rem;font-size:.92rem}.pricetable td:first-child{width:26%}}
/* timeline */
.vtimeline{margin-top:1.8rem;border-left:2px solid var(--a);padding-left:1.6rem;display:grid;gap:1.6rem}
.vtimeline .ev{position:relative}
.vtimeline .ev::before{content:"";position:absolute;left:-2.05rem;top:.3rem;width:14px;height:14px;border-radius:50%;background:var(--p);border:2px solid #fff}
.vtimeline .ev b{font-family:var(--fh);font-size:1.15rem;color:var(--p)}
.vtimeline .ev p{color:#57534c;margin:.2rem 0 0}
/* footer */
footer.giant .gname{font-family:var(--fh);font-size:clamp(2rem,9vw,4.2rem);line-height:1;color:#fff;margin-bottom:.8rem}
footer.min{padding:1.6rem 0 calc(5.4rem + env(safe-area-inset-bottom));font-size:.88rem}
/* mobilebar varianti */
.mobilebar.pill{left:50%;right:auto;transform:translateX(-50%);bottom:calc(12px + env(safe-area-inset-bottom));border-radius:999px;overflow:hidden;box-shadow:0 10px 28px rgba(0,0,0,.3);width:min(92vw,420px);padding-bottom:0}
.mobilebar.triple{grid-template-columns:1fr 1fr 1fr}
.mobilebar.triple a.mid{background:var(--a);color:#241f18}
.mobilebar.triple a:last-child{background:#fff;color:var(--p)}
.mobilebar.none{display:none!important}
@media(max-width:760px){body.mbar-none footer{padding-bottom:2.4rem}}
"""

TAB_JS = """
document.querySelectorAll('.tabs').forEach(function(t){
  const btns=t.querySelectorAll('button');
  btns.forEach(function(b){b.addEventListener('click',function(){
    btns.forEach(x=>x.classList.toggle('on',x===b));
    const scope=t.parentElement;
    scope.querySelectorAll('.tabpanel').forEach(p=>p.classList.toggle('on',p.id===b.dataset.panel));
  });});
});
"""

def header4(b, lay):
    ls = "".join(f'<a class="nl i18n" href="#{i}" data-en="{en}">{it}</a>' for i,it,en in NAV[b['arch']])
    return f"""<header class="nav-{lay['nav']}"><div class="wrap nav">
<a class="logo" href="#top">{esc(b['name'])}</a>
<nav class="links">{ls}
<span class="lang"><button data-lang="it" class="on">IT</button><button data-lang="en">EN</button></span>
<a class="btn" href="tel:+{b['tel']}">📞 <span class="i18n" data-en="Call">Chiama</span></a>
</nav></div></header>"""

def hero_head(b):
    return f"""<div class="zone">{esc(b['cat'])} · {esc(b['zone'])}</div>
<h1>{esc(b['name'])}</h1>
<p class="tag i18n" data-en="{esc(b['tag_en'])}">{esc(b['tag'])}</p>"""

def hero_cta(b, ghost=False):
    wa = wa_digits(b['tel'])
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{b['name']} {b['addr']}")
    second = (f'<a class="btn {"ghostw" if ghost else "alt"}" href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa
              else f'<a class="btn {"ghostw" if ghost else "alt"}" href="{maps}" target="_blank" rel="noopener"><span class="i18n" data-en="Directions">Indicazioni</span></a>')
    main_btn = f'<a class="btn {"light" if ghost else ""}" href="#prenota">{esc(b["cta"])}</a>'
    return main_btn, second

def mini_form(b):
    arch = b['arch']
    if arch == 'stay':
        return f"""<form {form_attrs(b,'f-hero')} onsubmit="event.preventDefault();sendForm('f-hero','stay')">
<label>Arrivo</label><input type="date" name="in">
<label>Partenza</label><input type="date" name="out">
<label>Ospiti</label><select name="guests"><option>2</option><option>3</option><option>4</option><option>5+</option></select>
<div class="cta"><button class="btn" type="submit" style="flex:1">{esc(b['cta'])}</button></div></form>"""
    if arch == 'boats':
        opts = "".join(f"<option>{esc(t)}</option>" for t,_,_,_ in b['boats'])
        return f"""<form {form_attrs(b,'f-hero')} onsubmit="event.preventDefault();sendForm('f-hero','boat')">
<label>Barca / servizio</label><select name="service">{opts}</select>
<label>Giorno</label><input type="date" name="day">
<label>Durata</label><select name="dur"><option>2 ore</option><option>Mezza giornata</option><option>Giornata intera</option></select>
<div class="cta"><button class="btn" type="submit" style="flex:1">{esc(b['cta'])}</button></div></form>"""
    return f"""<form {form_attrs(b,'f-hero')} onsubmit="event.preventDefault();sendForm('f-hero','table')">
<label>Giorno</label><input type="date" name="day">
<label>Persone</label><select name="guests"><option>2</option><option>3</option><option>4</option><option>5</option><option>6+</option></select>
<label>Nome</label><input type="text" name="name" placeholder="Il tuo nome">
<div class="cta"><button class="btn" type="submit" style="flex:1">{esc(b['cta'])}</button></div></form>"""

def hero4(b, lay):
    style = lay['hero']
    badges = "".join(f"<span>{esc(x)}</span>" for x in b.get('badges',[]))
    head = hero_head(b)
    if style == 'full':
        m,s = hero_cta(b, ghost=True)
        return f"""<div class="hero full" id="top"><img class="bgimg" src="{img(b['img'])}" alt="{esc(b['name'])}">
<div class="wrap in">{head}<div class="cta">{m}{s}</div><div class="badges">{badges}</div></div></div>"""
    if style == 'form':
        return f"""<div class="hero formhero" id="top"><img class="bgimg" src="{img(b['img'])}" alt="{esc(b['name'])}">
<div class="wrap in"><div>{head}<div class="badges">{badges}</div></div>
<div class="formcard">{mini_form(b)}</div></div></div>"""
    if style == 'collage':
        g = b.get('gallery') or [b['img'], b['img2'], b['img']]
        m,s = hero_cta(b)
        return f"""<div class="hero collage" id="top"><div class="wrap">{head}
<div class="cta">{m}{s}</div>
<div class="grid3"><img src="{img(b['img'],1200)}" alt="{esc(b['name'])}"><img src="{img(g[1],800)}" alt="" loading="lazy"><img src="{img(g[2],800)}" alt="" loading="lazy"></div>
</div></div>"""
    if style == 'type':
        m,s = hero_cta(b)
        return f"""<div class="hero type" id="top"><div class="wrap">{head}
<div class="cta">{m}{s}</div><div class="chips">{badges}</div>
<div class="strip"><img src="{img(b['img'],1600)}" alt="{esc(b['name'])}"></div></div></div>"""
    if style == 'splitrev':
        m,s = hero_cta(b)
        return f"""<div class="hero splitrev" id="top"><div class="wrap in">
<div class="ph"><img src="{img(b['img'],1200)}" alt="{esc(b['name'])}"></div>
<div>{head}<div class="cta">{m}{s}</div><div class="chips">{badges}</div></div>
</div></div>"""
    if style == 'poster':
        m,s = hero_cta(b)
        return f"""<div class="hero poster" id="top"><div class="wrap in"><div class="frame">{head}
<div class="cta">{m}{s}</div><div class="badges">{badges}</div>
<div class="posterimg"><img src="{img(b['img'],1200)}" alt="{esc(b['name'])}"></div></div></div></div>"""
    if style == 'polaroid':
        m,s = hero_cta(b)
        return f"""<div class="hero polaroid" id="top"><div class="wrap in">
<div>{head}<p class="hand">Benvenuti a casa nostra!</p><div class="cta">{m}{s}</div><div class="chips">{badges}</div></div>
<figure class="pol" style="margin:0"><img src="{img(b['img'],1000)}" alt="{esc(b['name'])}"><figcaption>{esc(b['name'])} · {esc(b['zone'])}</figcaption></figure>
</div></div>"""
    if style == 'editorial':
        m,s = hero_cta(b)
        return f"""<div class="hero editorial" id="top"><div class="wrap in">{head}
<div class="cta">{m}{s}</div>
<div class="edimg"><img src="{img(b['img'],1600)}" alt="{esc(b['name'])}"></div></div></div>"""
    # split
    m,s = hero_cta(b)
    return f"""<div class="hero split" id="top"><div class="wrap in">
<div>{head}<div class="cta">{m}{s}</div><div class="chips">{badges}</div></div>
<div class="ph"><img src="{img(b['img'],1200)}" alt="{esc(b['name'])}"></div>
</div></div>"""

def about4(b, sp):
    from build_sites3 import about_sec
    return about_sec(b, sp)

def cards_of(b):
    arch = b['arch']
    if arch == 'trattoria' or arch == 'beauty':
        return [(t,d,k,"") for t,d,k in b['cards']]
    if arch == 'stay':
        return [(t,d,k,m) for t,d,k,m in b['rooms']]
    if arch == 'shop':
        return [(t,d,k,m) for t,d,k,m in b['products']]
    if arch == 'boats':
        return [(t,d,k,m) for t,d,k,m in b['boats']]
    return []

def card_html(b, t, d, k, m):
    if b['arch'] == 'boats':
        return f'<div class="ticket"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="meta">{esc(m)}</p></div></div>'
    if b['slug'] == 'alimentari-manzolini':
        return f'<div class="tagcard"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="meta">{esc(m)}</p></div>'
    meta = f'<p class="meta">{esc(m)}</p>' if m else ""
    return f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p>{meta}</div></div>'

def main4(b, sp, lay):
    arch = b['arch']; main = lay['main']
    note_demo = {
      'trattoria': 'Menu dimostrativo: piatti e prezzi definitivi saranno concordati con il titolare.',
      'stay': 'Contenuti dimostrativi: sistemazioni, servizi e tariffe saranno concordati con il titolare.',
      'beauty': 'Elenco dimostrativo: servizi e prezzi saranno concordati con il titolare.',
      'shop': 'Vetrina dimostrativa: prodotti e prezzi saranno concordati con il titolare.',
      'boats': 'Flotta dimostrativa: barche e tariffe saranno concordate con il titolare.',
      'services': ''}[arch]
    titles = {
      'trattoria': ("Il menu","Dalla nostra cucina"), 'stay': ("Soggiorno", b.get('rooms_title','Le nostre sistemazioni')),
      'beauty': ("Servizi", b.get('services_title','I nostri trattamenti')), 'shop': ("La selezione", b.get('products_title','I nostri prodotti')),
      'boats': ("La flotta", b.get('boats_title','Le nostre barche')), 'services': ("Servizi", b.get('services_title','Cosa facciamo'))}[arch]
    anchor = {'trattoria':'menu','stay':'camere','beauty':'servizi','shop':'prodotti','boats':'barche','services':'servizi'}[arch]
    intro = f'<p class="lead">{esc(b.get("menu_intro",""))}</p>' if arch=='trattoria' else ""
    chips = ""
    if arch == 'stay':
        chips = '<div class="chips">' + "".join(f"<span>{esc(x)}</span>" for x in b.get('amenities',[])) + "</div>"
    if arch == 'shop':
        chips = '<div class="chips">' + "".join(f"<span>{esc(x)}</span>" for x in b.get('chips',[])) + "</div>"

    if main == 'tabs' and arch == 'trattoria':
        btns = ""; panels = ""
        for i,(cat, items) in enumerate(b['menu']):
            btns += f'<button data-panel="tp-{i}" class="{"on" if i==0 else ""}">{esc(cat)}</button>'
            rows = "".join(f'<div class="mi"><span class="n">{esc(n)}<span class="d">{esc(d)}</span></span><span class="dots"></span></div>' for n,d in items)
            panels += f'<div class="tabpanel {"on" if i==0 else ""}" id="tp-{i}"><div class="menu"><div>{rows}</div></div></div>'
        body = f'<div class="tabs">{btns}</div>{panels}'
    elif main == 'accordion' and arch == 'beauty':
        items = "".join(f'<details><summary><span class="n">{i+1:02d}</span><b>{esc(n)}</b></summary><div class="body">{esc(d)}<br><span class="note">Su appuntamento — prezzo da confermare con il titolare.</span></div></details>' for i,(n,d) in enumerate(b['services']))
        body = f'<div class="acc">{items}</div>'
    elif main == 'table' and arch == 'beauty':
        rows = "".join(f'<tr><td>{esc(n)}</td><td>{esc(d)}</td><td>su appuntamento</td></tr>' for n,d in b['services'])
        body = f'<table class="pricetable">{rows}</table>'
    elif main == 'hscroll':
        body = '<div class="hscroll">' + "".join(card_html(b,*c) for c in cards_of(b)) + "</div>"
    elif main == 'zigzag':
        rows = ""
        for t,d,k,m in cards_of(b):
            rows += f'<div class="row"><div class="ph"><img src="{img(k,900)}" alt="{esc(t)}" loading="lazy"></div><div><h3>{esc(t)}</h3><p>{esc(d)}</p>{f"<p class=meta>{esc(m)}</p>" if m else ""}</div></div>'
        body = f'<div class="zig">{rows}</div>'
    elif main == 'timeline':
        evs = []
        if b['slug'] == 'agriturismo-patch-of-heaven':
            evs = [("Si sale","In auto o a piedi, tra i sentieri sopra Claino con Osteno."),("Si arriva","La vista sul lago di Lugano ripaga il viaggio."),("Si mangia","Cucina lombarda ed emiliana con i prodotti dell'azienda."),("Si resta","Notti tranquille tra lago e montagna.")]
        elif b['slug'] == 'ristoro-del-pellegrino':
            evs = [("Santuario della Caravina","Il santuario mariano a pochi passi dal ristoro."),("La nostra terrazza","La sosta con vista lago, prima o dopo la visita."),("Villa Fogazzaro","La villa del romanzo, sul lago a Oria.")]
        elif b['slug'] == 'la-trattoria-costantin':
            evs = [("Le origini","Una trattoria storica nel cuore di Menaggio, conosciuta da generazioni."),("Oggi","Cucina italiana e pizza, con la stessa accoglienza di sempre."),("Il nuovo sito","Menu aggiornato e prenotazione online, all'altezza della nostra storia.")]
        items = "".join(f'<div class="ev"><b>{esc(t)}</b><p>{esc(d)}</p></div>' for t,d in evs)
        cards = "".join(card_html(b,*c) for c in cards_of(b))
        body = f'<div class="vtimeline">{items}</div><div class="cards">{cards}</div>'
    else:
        # std: riusa le sezioni v3 per archetype
        from build_sites3 import main_sec
        return main_sec(b, sp)

    sec = f"""<section class="alt" id="{anchor}"><div class="wrap">
<div class="kicker">{titles[0]}</div><h2>{esc(titles[1])}</h2>{intro}{chips}{body}
{('<p class="note">'+note_demo+'</p>') if note_demo else ''}
{stats_html(b, sp)}
</div></section>"""
    # blocco prenotazione
    kind = {'trattoria':'table','stay':'stay','beauty':'appt','shop':'order','boats':'boat','services':'quote'}[arch]
    extra = ""
    if arch == 'stay':
        near = "".join(f'<div class="card"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d in b.get('nearby',[]))
        extra = f"""<section><div class="wrap"><div class="kicker">Nei dintorni</div><h2>Cosa fare nei dintorni</h2><div class="cards">{near}</div></div></section>"""
    if arch == 'boats':
        near = "".join(f'<div class="card"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d in b.get('nearby',[]))
        extra = f"""<section><div class="wrap"><div class="kicker">Itinerari</div><h2>Dove andare in barca</h2><div class="cards">{near}</div></div></section>"""
    if arch == 'services':
        steps = "".join(f'<div class="step"><div class="num">{i+1}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i,(t,d) in enumerate(b['steps']))
        extra = f"""<section><div class="wrap"><div class="kicker">Come funziona</div><h2>Dalla richiesta al lavoro finito</h2><div class="steps">{steps}</div></div></section>"""
    return sec + extra + booking_block(b, sp, kind)

def footer4(b, lay):
    wa = wa_digits(b['tel'])
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{b['name']} {b['addr']}")
    demo = "Anteprima dimostrativa preparata da Mattia (San Nazzaro Val Cavargna) per presentare il progetto del sito. Foto di repertorio (Unsplash) da sostituire con le foto reali dell'attività; testi, orari, menu e servizi da confermare con il titolare prima della pubblicazione."
    if lay['footer'] == 'giant':
        foot = f"""<footer class="giant"><div class="wrap">
<div class="gname">{esc(b['name'])}</div>
{esc(b['addr'])} · {esc(b['phone'])}
<div class="demo">{demo}</div></div></footer>"""
    elif lay['footer'] == 'min':
        foot = f"""<footer class="min"><div class="wrap"><b>{esc(b['name'])}</b> · {esc(b['addr'])} · {esc(b['phone'])}<div class="demo">{demo}</div></div></footer>"""
    else:
        foot = f"""<footer><div class="wrap"><b>{esc(b['name'])}</b> · {esc(b['addr'])} · {esc(b['phone'])}<div class="demo">{demo}</div></div></footer>"""
    if lay['mbar'] == 'none':
        bar = ""
    elif lay['mbar'] == 'triple':
        mid = f'<a class="mid" href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa else f'<a class="mid" href="{maps}" target="_blank" rel="noopener">Indicazioni</a>'
        bar = f'<div class="mobilebar triple"><a href="tel:+{b["tel"]}">📞 Chiama</a>{mid}<a href="#prenota">Prenota</a></div>'
    elif lay['mbar'] == 'pill':
        second = f'<a href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa else f'<a href="{maps}" target="_blank" rel="noopener">Indicazioni</a>'
        bar = f'<div class="mobilebar pill"><a href="tel:+{b["tel"]}">📞 Chiama</a>{second}</div>'
    else:
        second = f'<a href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa else f'<a href="{maps}" target="_blank" rel="noopener">Indicazioni</a>'
        bar = f'<div class="mobilebar"><a href="tel:+{b["tel"]}">📞 Chiama</a>{second}</div>'
    return foot + bar + f"""
<dialog id="lb"><img alt="Foto ingrandita"></dialog>
<script>{JS3}{TAB_JS}</script>"""

def site_html4(b):
    sp = SPEC[b['slug']]; lay = LAY[b['slug']]
    p,a,bg,ink = sp['pal']
    fh, fb = FONTS3[sp['font']]
    ld = {"@context":"https://schema.org","@type":"LocalBusiness","name":b['name'],"description":b['tag'],"telephone":b['phone'],"address":b['addr']}
    if b.get('email'): ld["email"] = b['email']
    secs = {"about": about4(b, sp), "main": main4(b, sp, lay), "gallery": gallery_sec(b, sp), "faq": faq_sec(b), "contact": contact_sec(b)}
    body_secs = "".join(secs[k] for k in sp['order'])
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
<link href="{font_url(sp['font'])}" rel="stylesheet">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>:root{{--p:{p};--a:{a};--bg:{bg};--ink:{ink};--fh:'{fh}',Georgia,serif;--fb:'{fb}',system-ui,sans-serif}}{BASE}{FAM_CSS}{STRUCT_CSS}</style>
</head>
<body class="fam-{sp['fam']} w-{lay['width']}{' mbar-none' if lay['mbar']=='none' else ''}">
<div class="ribbon">✨ <b>Anteprima gratuita</b> preparata da Mattia per {esc(b['name'])} — contenuti e foto da confermare con il titolare</div>
{header4(b, lay)}
{hero4(b, lay)}
{DIVIDERS[sp['divider']]}
{body_secs}
{footer4(b, lay)}
</body>
</html>
"""

def main():
    assert len(B) == 21 and set(LAY) == {b['slug'] for b in B}
    for b in B:
        d = os.path.join(OUT, "siti", b['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(site_html4(b))
    from build_sites3 import hub_html
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(hub_html())
    print("OK: 21 siti v4 (strutture diverse) + hub")

if __name__ == "__main__":
    main()
