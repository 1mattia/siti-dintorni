#!/usr/bin/env python3
# v3: 21 grafiche diverse, una per azienda. Colori naturali, niente neon.
import html, json, os, urllib.parse
from build_sites import B, IMG, img, wa_digits, esc

OUT = os.path.dirname(os.path.abspath(__file__))

FONTS3 = {
 "fraunces": ("Fraunces","Inter"), "playfair": ("Playfair Display","Source Sans 3"),
 "dm": ("DM Serif Display","DM Sans"), "baskerville": ("Libre Baskerville","Work Sans"),
 "cormorant": ("Cormorant Garamond","Montserrat"), "sora": ("Sora","Inter"),
 "lora": ("Lora","Karla"), "marcellus": ("Marcellus","Jost"),
 "oswald": ("Oswald","Inter"), "archivo": ("Archivo","Inter"),
 "caveat": ("Fraunces","Inter"),  # + Caveat accent
}
def font_url(name):
    f1,f2 = FONTS3[name]
    q = lambda s: s.replace(" ","+")
    extra = "&family=Caveat:wght@600" if name in ("caveat","lora") else ""
    return f"https://fonts.googleapis.com/css2?family={q(f1)}:wght@500;600;700&family={q(f2)}:wght@400;500;600;700{extra}&display=swap"

# palette naturali: (primario, accento tenue, fondo, inchiostro)
SPEC = {
 "sapori-in-centro": dict(fam="osteria", pal=("#7A2E22","#C08552","#FAF3E7","#2B2118"), font="fraunces", hero="full", menu="cards", stats="stamps", gallery="grid", divider="gingham", order=["about","main","gallery","faq","contact"]),
 "crotto-campo": dict(fam="bosco", pal=("#2F4A34","#8FA382","#F1F3EA","#22301F"), font="baskerville", hero="arch", menu="leaders", stats="inline", gallery="arch", divider="leaf", order=["main","about","gallery","faq","contact"]),
 "de-gusta": dict(fam="giornata", pal=("#8C5A33","#C9A227","#FAF4E8","#33261A"), font="dm", hero="split", menu="day", stats="inline", gallery="grid", divider="none", order=["main","about","gallery","faq","contact"]),
 "armony-by-genny": dict(fam="minimal", pal=("#6E5A6E","#B79B8A","#FBF8F6","#33302E"), font="cormorant", hero="minimal", menu="rows", stats="inline", gallery="grid", divider="line", order=["about","main","gallery","faq","contact"]),
 "raimondo-hair-diffusion": dict(fam="barber", pal=("#23272E","#A98A5B","#F4F1EA","#23272E"), font="oswald", hero="full", menu="rows", stats="stamps", gallery="grid", divider="pole", order=["main","about","gallery","faq","contact"]),
 "bar-trattoria-la-cusinese": dict(fam="poster", pal=("#6B3E26","#B4654A","#F7EFE0","#3A2A1C"), font="fraunces", hero="poster", menu="poster", stats="stamps", gallery="frame", divider="none", order=["about","main","gallery","faq","contact"]),
 "campeggio-san-rocco": dict(fam="outdoor", pal=("#2E5E4E","#C2A15C","#F2F0E4","#26332B"), font="sora", hero="full", menu="cards", stats="patches", gallery="grid", divider="contour", order=["main","about","gallery","faq","contact"]),
 "sied-srl": dict(fam="tecnico", pal=("#274156","#8FA3B5","#EEF1F4","#22303C"), font="sora", hero="split", menu="specs", stats="inline", gallery="grid", divider="grid", order=["main","about","gallery","faq","contact"]),
 "trattoria-della-vigna": dict(fam="editoriale", pal=("#5C374C","#A98A5B","#FAF5EC","#32262B"), font="playfair", hero="editorial", menu="leaders", stats="quote", gallery="frame", divider="line", order=["about","main","gallery","faq","contact"]),
 "il-crotto-del-lago": dict(fam="mediterraneo", pal=("#31565F","#C08552","#F6F1E7","#26383B"), font="fraunces", hero="arch", menu="leaders", stats="inline", gallery="arch", divider="tile", order=["main","about","gallery","faq","contact"]),
 "agriturismo-patch-of-heaven": dict(fam="alpino", pal=("#4A6741","#C2A15C","#F4F5EC","#2C3627"), font="lora", hero="split", menu="cards", stats="inline", gallery="grid", divider="mountain", order=["about","main","gallery","faq","contact"]),
 "ristoro-del-pellegrino": dict(fam="pietra", pal=("#3E4A4F","#B09A6A","#EFF1EC","#2C3438"), font="baskerville", hero="full", menu="leaders", stats="inline", gallery="frame", divider="none", order=["main","about","gallery","faq","contact"]),
 "alimentari-manzolini": dict(fam="mercato", pal=("#7A3B2E","#C2A15C","#FBF4E3","#38271E"), font="playfair", hero="split", menu="tags", stats="stamps", gallery="grid", divider="awning", order=["main","about","gallery","faq","contact"]),
 "pizzeria-lugano": dict(fam="retro", pal=("#8C3B24","#D9B166","#FBF2DF","#38241A"), font="oswald", hero="poster", menu="board", stats="stamps", gallery="grid", divider="checker", order=["main","about","gallery","faq","contact"]),
 "ristorante-la-baita": dict(fam="lavagna", pal=("#3A3A34","#C9B458","#F5F1E6","#2E2E28"), font="lora", hero="split", menu="chalk", stats="inline", gallery="frame", divider="none", order=["about","main","gallery","faq","contact"]),
 "la-trattoria-costantin": dict(fam="storico", pal=("#5E2F28","#B09A6A","#F8F0E2","#3A2A22"), font="playfair", hero="full", menu="leaders", stats="quote", gallery="frame", divider="line", order=["about","main","gallery","faq","contact"]),
 "hotel-riviera": dict(fam="deco", pal=("#1E3A4C","#A98A5B","#F3EFE6","#26333B"), font="marcellus", hero="full", menu="cards", stats="inline", gallery="frame", divider="deco", order=["main","about","gallery","faq","contact"]),
 "bb-a-casa-di-anna": dict(fam="casa", pal=("#7A5C7E","#D9B8A3","#FAF4EE","#38302F"), font="caveat", hero="polaroid", menu="cards", stats="inline", gallery="polaroid", divider="none", order=["about","main","gallery","faq","contact"]),
 "lido-di-lenno": dict(fam="spiaggia", pal=("#2E6B74","#D9C08A","#F7F2E4","#2C3A3C"), font="dm", hero="full", menu="cards", stats="inline", gallery="arch", divider="wave", order=["main","about","gallery","faq","contact"]),
 "nautic-planet": dict(fam="nautico", pal=("#1F3A4D","#B4654A","#F4EFE3","#24333C"), font="archivo", hero="full", menu="tickets", stats="inline", gallery="grid", divider="rope", order=["main","about","gallery","faq","contact"]),
 "giemme": dict(fam="boutique", pal=("#35324A","#B09A6A","#F6F3EE","#2C2A33"), font="cormorant", hero="editorial", menu="asym", stats="inline", gallery="grid", divider="line", order=["about","main","gallery","faq","contact"]),
}

BASE = """
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:var(--fb);color:var(--ink);background:#fff;line-height:1.65;overflow-x:hidden}
h1,h2,h3{font-family:var(--fh);line-height:1.12;margin:0 0 .55rem;font-weight:600}
h2{font-size:clamp(1.5rem,4.5vw,2.25rem)}
p{margin:.4rem 0}
img{max-width:100%;display:block}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 clamp(16px,4vw,28px)}
.ribbon{background:#1c1c1c;color:#eee;font-size:.8rem;text-align:center;padding:.5rem 1rem}
.ribbon b{color:#E3C878}
header{position:sticky;top:0;background:color-mix(in srgb,#fff 95%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid #ece7dd;z-index:60}
.nav{display:flex;align-items:center;justify-content:space-between;gap:.8rem;padding:.6rem 0;min-height:56px}
.logo{font-family:var(--fh);font-weight:700;font-size:clamp(1rem,3.5vw,1.22rem);color:var(--p);text-decoration:none;padding:.6rem 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.links{display:flex;gap:1rem;align-items:center;font-size:.94rem}
.links a.nl{text-decoration:none;color:#4a4640;padding:.5rem .1rem}
.links a.nl:hover{color:var(--p)}
.lang{display:flex;gap:.25rem;flex:none}
.lang button{border:1px solid #ddd6c8;background:#fff;border-radius:999px;padding:.3rem .65rem;cursor:pointer;font-size:.8rem;min-height:36px}
.lang button.on{background:var(--p);color:#fff;border-color:var(--p)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.45rem;background:var(--p);color:#fff!important;text-decoration:none;padding:.75rem 1.35rem;border-radius:999px;font-weight:600;border:2px solid var(--p);min-height:48px;font-size:1rem;cursor:pointer}
.btn.alt{background:transparent;color:var(--p)!important}
.btn.light{background:#fff;color:var(--p)!important;border-color:#fff}
.btn.ghostw{background:rgba(255,255,255,.14);color:#fff!important;border-color:rgba(255,255,255,.65)}
.kicker{color:var(--p);font-weight:700;text-transform:uppercase;letter-spacing:.14em;font-size:.74rem;margin-bottom:.35rem}
.zone{text-transform:uppercase;letter-spacing:.16em;font-size:.75rem;font-weight:700}
section{padding:clamp(2.6rem,7vw,4.2rem) 0}
section.alt{background:var(--bg)}
.lead{max-width:44rem;color:#4a4640;font-size:1.05rem}
.cta{display:flex;gap:.65rem;flex-wrap:wrap;margin-top:1.25rem}
.badges{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:1.1rem}
.badges span{padding:.3rem .75rem;border-radius:999px;font-size:.82rem}
.chips{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:1rem}
.chips span{background:var(--bg);border:1px solid #e3dac8;color:var(--p);padding:.35rem .8rem;border-radius:999px;font-size:.86rem;font-weight:600}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:clamp(1.4rem,4vw,3rem);align-items:center}
.ph{overflow:hidden}
.ph img{width:100%;height:100%;aspect-ratio:4/3;object-fit:cover}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr));gap:1rem;margin-top:1.5rem}
.card{background:#fff;border:1px solid #eee5d5;overflow:hidden;display:flex;flex-direction:column}
.card img{width:100%;aspect-ratio:16/10;object-fit:cover}
.card .b{padding:1.05rem 1.15rem 1.25rem}
.card h3{color:var(--p);font-size:1.12rem}
.card p{color:#57534c;font-size:.95rem;margin:0}
.card .meta{margin-top:.6rem;font-size:.85rem;color:var(--p);font-weight:600}
.menu{margin-top:1.4rem;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:1.6rem 2.4rem}
.menu h3{color:var(--p);border-bottom:2px solid var(--a);padding-bottom:.4rem}
.mi{display:flex;align-items:baseline;gap:.5rem;padding:.45rem 0}
.mi .n{font-weight:600}
.mi .dots{flex:1;border-bottom:2px dotted #cfc6b2;min-width:1.2rem}
.mi .d{display:block;color:#6b665c;font-size:.88rem;font-weight:400}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(220px,100%),1fr));gap:.8rem;margin-top:1.4rem}
.gallery button{border:0;padding:0;background:none;cursor:pointer;overflow:hidden}
.gallery img{width:100%;aspect-ratio:4/3;object-fit:cover;transition:transform .35s}
.gallery button:hover img{transform:scale(1.05)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(190px,100%),1fr));gap:1rem;margin-top:1.5rem}
.stat{background:var(--p);color:#fff;padding:1.25rem;text-align:center}
.stat b{display:block;font-family:var(--fh);font-size:clamp(1.35rem,4vw,1.85rem);color:var(--a)}
.stat span{font-size:.9rem;opacity:.93}
.bookbar{background:#fff;border:1px solid #eee5d5;box-shadow:0 14px 36px rgba(60,45,20,.14);padding:1rem;display:grid;grid-template-columns:1fr 1fr 1fr auto;gap:.7rem;margin-top:-2.2rem;position:relative;z-index:5}
.bookbar label{font-size:.76rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:#6b665c;display:block}
.bookbar input,.bookbar select{width:100%;padding:.65rem .7rem;border:1px solid #ddd6c8;font:inherit;min-height:48px;background:#fff}
.bookbar .go{align-self:end}
.formcard{background:#fff;border:1px solid #eee5d5;padding:clamp(1.1rem,3vw,1.6rem);box-shadow:0 8px 26px rgba(60,45,20,.07)}
.formcard .row{display:grid;grid-template-columns:1fr 1fr;gap:.8rem}
.formcard label{font-size:.8rem;font-weight:700;color:#57534c;display:block;margin-top:.7rem}
.formcard input,.formcard select,.formcard textarea{width:100%;padding:.65rem .7rem;border:1px solid #ddd6c8;font:inherit;min-height:48px;background:#fff}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:1rem;margin-top:1.5rem}
.step{background:#fff;border:1px solid #eee5d5;padding:1.2rem}
.step .num{width:42px;height:42px;border-radius:50%;background:var(--p);color:#fff;display:flex;align-items:center;justify-content:center;font-family:var(--fh);font-size:1.15rem;margin-bottom:.6rem}
details.faq{background:#fff;border:1px solid #eee5d5;padding:.9rem 1.1rem;margin-top:.7rem}
details.faq summary{cursor:pointer;font-weight:600;color:var(--p);min-height:44px;padding:.55rem 0;display:flex;align-items:center}
details.faq p{color:#57534c}
.map{border:0;width:100%;height:320px;background:#e9e4d8}
.contact{background:#fff;border:1px solid #eee5d5;padding:clamp(1.1rem,3vw,1.6rem);box-shadow:0 8px 26px rgba(60,45,20,.07)}
.contact .big{font-family:var(--fh);font-size:1.3rem;color:var(--p)}
.note{font-size:.85rem;color:#8a8478}
footer{background:#1c1c1c;color:#ddd;padding:2.4rem 0 calc(6rem + env(safe-area-inset-bottom));font-size:.93rem}
footer .demo{color:#9a958a;font-size:.82rem;margin-top:1.1rem;border-top:1px solid #2c2c2c;padding-top:1rem}
.mobilebar{display:none}
dialog#lb{border:0;padding:0;background:transparent;max-width:min(94vw,900px)}
dialog#lb img{width:100%}
dialog#lb::backdrop{background:rgba(0,0,0,.75)}
.divider{display:block;width:100%;height:auto}
@media(max-width:900px){.links a.nl{display:none}}
@media(max-width:760px){
.grid2{grid-template-columns:1fr}
.bookbar{grid-template-columns:1fr 1fr;margin-top:1rem}
.bookbar .go{grid-column:1/-1}
.formcard .row{grid-template-columns:1fr}
.mobilebar{display:grid;grid-template-columns:1fr 1fr;position:fixed;bottom:0;left:0;right:0;z-index:70;box-shadow:0 -3px 16px rgba(0,0,0,.2);padding-bottom:env(safe-area-inset-bottom);background:var(--p)}
.mobilebar a{text-align:center;padding:.95rem .4rem;text-decoration:none;font-weight:700;color:#fff;background:var(--p);min-height:52px;display:flex;align-items:center;justify-content:center}
.mobilebar a:last-child{background:var(--a);color:#241f18}
}
@media(max-width:640px){.logo{font-size:.92rem}header .btn{padding:.55rem .85rem;font-size:.92rem}.lang button{padding:.3rem .5rem}}
@media(max-width:420px){.bookbar{grid-template-columns:1fr}.cta .btn{flex:1 1 auto}}
"""

FAM_CSS = """
/* --- hero comuni --- */
.hero{position:relative}
.hero.full{color:#fff;background:#141414}
.hero.full .bgimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}
.hero.full::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(16,13,8,.62),rgba(16,13,8,.38) 45%,rgba(16,13,8,.66))}
.hero.full .in{position:relative;z-index:1;padding:clamp(3rem,10vw,5.5rem) 0 clamp(2.6rem,8vw,4.5rem)}
.hero.full .zone{color:#EED9A8;text-shadow:0 1px 8px rgba(0,0,0,.5)}
.hero.full .tag{text-shadow:0 1px 10px rgba(0,0,0,.55)}
.hero h1{font-size:clamp(2.1rem,8.5vw,3.9rem);margin:.45rem 0 .6rem;max-width:15ch}
.hero .tag{font-size:clamp(1.02rem,3.4vw,1.25rem);max-width:34rem}
.hero.full .badges span{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.45)}
.hero.split{background:var(--bg)}
.hero.split .in{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(1.2rem,4vw,3rem);align-items:center;padding:clamp(2.6rem,8vw,4.5rem) 0}
.hero.split .tag{color:#4a4640}
.hero.split .zone{color:var(--p)}
.hero.split .ph{box-shadow:0 18px 44px rgba(60,45,20,.2)}
.hero.arch .ph img{border-radius:999px 999px 18px 18px}
.hero.arch .ph{border-radius:999px 999px 18px 18px}
.hero.poster{background:var(--bg);text-align:center}
.hero.poster .in{padding:clamp(2.4rem,7vw,4rem) 0}
.hero.poster .frame{border:3px double var(--p);padding:clamp(1.4rem,5vw,2.6rem);background:#fff;max-width:760px;margin:0 auto}
.hero.poster h1{max-width:none;margin-left:auto;margin-right:auto}
.hero.poster .tag{margin:0 auto}
.hero.poster .cta{justify-content:center}
.hero.poster .badges{justify-content:center}
.hero.poster .badges span{border:1.5px solid var(--p);color:var(--p);background:transparent}
.hero.poster .zone{color:var(--a)}
.hero.poster .posterimg{margin-top:1.4rem}
.hero.poster .posterimg img{width:100%;aspect-ratio:16/9;object-fit:cover}
.hero.editorial{background:#fff;border-bottom:3px solid var(--ink)}
.hero.editorial .in{padding:clamp(2.2rem,7vw,4rem) 0 0}
.hero.editorial .zone{color:var(--a);border-bottom:1px solid #ddd6c8;padding-bottom:.6rem;display:block}
.hero.editorial h1{font-size:clamp(2.4rem,9vw,4.4rem);max-width:16ch}
.hero.editorial .tag{font-style:italic;color:#4a4640}
.hero.editorial .edimg{margin-top:1.6rem}
.hero.editorial .edimg img{width:100%;aspect-ratio:21/9;object-fit:cover}
.hero.minimal{background:#fff;text-align:left}
.hero.minimal .in{padding:clamp(3rem,10vw,5rem) 0 clamp(2rem,6vw,3rem)}
.hero.minimal h1{font-weight:500;letter-spacing:.01em}
.hero.minimal .zone{color:var(--a)}
.hero.minimal .rule{width:64px;height:2px;background:var(--a);margin:1.2rem 0}
.hero.minimal .strip{margin-top:1.8rem}
.hero.minimal .strip img{width:100%;aspect-ratio:21/8;object-fit:cover}
.hero.polaroid{background:var(--bg)}
.hero.polaroid .in{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(1.4rem,4vw,3rem);align-items:center;padding:clamp(2.6rem,8vw,4.5rem) 0}
.hero.polaroid .zone{color:var(--p)}
.hero.polaroid .pol{background:#fff;padding:.7rem .7rem 2.4rem;box-shadow:0 16px 38px rgba(60,45,20,.22);transform:rotate(2deg);max-width:calc(100% - 14px);margin:0 auto}
.hero.polaroid .pol img{width:100%;aspect-ratio:4/3;object-fit:cover}
.hero.polaroid .pol figcaption{font-family:Caveat,cursive;font-size:1.35rem;text-align:center;color:#57534c;margin-top:.5rem}
.hand{font-family:Caveat,cursive;font-size:1.4rem;color:var(--p)}
@media(max-width:760px){.hero.split .in,.hero.polaroid .in{grid-template-columns:1fr}.hero.editorial .edimg img{aspect-ratio:16/10}}

/* --- famiglie --- */
.fam-osteria .gingham{height:14px;background:repeating-conic-gradient(#b4654a 0 25%,#f3e3d3 0 50%) 0 0/28px 28px}
.fam-osteria .card{border-radius:14px}
.fam-osteria .card img{border-radius:0}
.fam-osteria .btn{border-radius:10px}
.fam-osteria .stamp{display:inline-block;border:2px solid var(--p);color:var(--p);border-radius:50%;width:92px;height:92px;align-items:center;justify-content:center;text-align:center;font-family:var(--fh);transform:rotate(-8deg);padding:.4rem;font-size:.8rem}
.fam-bosco .card{border-radius:18px 18px 18px 4px}
.fam-bosco .btn{border-radius:999px 999px 999px 6px}
.fam-bosco .gallery button{border-radius:120px 120px 14px 14px}
.fam-bosco .gallery img{border-radius:120px 120px 14px 14px}
.fam-giornata .card{border-radius:22px}
.fam-giornata .btn{border-radius:999px}
.fam-giornata .daysteps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:1rem;margin-top:1.5rem}
.fam-giornata .daystep{background:#fff;border:1.5px dashed var(--a);border-radius:20px;padding:1.2rem}
.fam-giornata .daystep .when{font-family:Caveat,cursive;font-size:1.5rem;color:var(--p)}
.fam-minimal .card{border:0;border-top:1px solid #e6dfd2;box-shadow:none}
.fam-minimal .btn{border-radius:0;text-transform:uppercase;letter-spacing:.08em;font-size:.88rem}
.fam-minimal .stat{background:#fff;color:var(--ink);border-top:1px solid #e6dfd2;text-align:left;padding:1rem 0}
.fam-minimal .stat b{color:var(--p)}
.fam-minimal h2{font-weight:500}
.fam-barber header{background:#23272E;border-bottom:3px solid var(--a)}
.fam-barber .logo{color:#F4F1EA;text-transform:uppercase;letter-spacing:.06em}
.fam-barber .links a.nl{color:#cfc9ba}
.fam-barber .lang button{background:transparent;color:#F4F1EA;border-color:#4a5058}
.fam-barber .lang button.on{background:var(--a);color:#23272E;border-color:var(--a)}
.fam-barber .btn{background:var(--a);border-color:var(--a);color:#23272E!important;border-radius:4px;text-transform:uppercase;letter-spacing:.05em}
.fam-barber .btn.ghostw{background:rgba(35,39,46,.35);color:#F4F1EA!important;border-color:rgba(244,241,234,.7)}
.fam-barber .btn.light{background:#F4F1EA;border-color:#F4F1EA}
.fam-barber .btn.alt{background:transparent;color:var(--a)!important}
.fam-barber h1,.fam-barber h2,.fam-barber h3{text-transform:uppercase;letter-spacing:.03em}
.fam-barber .pole{height:10px;background:repeating-linear-gradient(45deg,#7A2E22 0 16px,#F4F1EA 16px 32px,#274156 32px 48px)}
.fam-barber .card{border-radius:4px}
.fam-poster .btn{border-radius:0;text-transform:uppercase;letter-spacing:.06em}
.fam-poster .card{border:2px solid var(--p);border-radius:0;box-shadow:6px 6px 0 var(--a)}
.fam-poster .gallery button{border:6px solid #fff;box-shadow:0 6px 18px rgba(60,45,20,.18)}
.fam-outdoor .card{border-radius:14px}
.fam-outdoor .patch{display:inline-flex;flex-direction:column;align-items:center;justify-content:center;width:118px;height:118px;border-radius:50%;background:var(--p);color:#fff;border:3px dashed #F2F0E4;text-align:center;padding:.6rem;margin:.3rem}
.fam-outdoor .patch b{font-family:var(--fh);font-size:1.05rem;color:#E8D9AE}
.fam-outdoor .patch span{font-size:.72rem}
.fam-outdoor .btn{border-radius:8px}
.fam-tecnico body{background:#EEF1F4}
.fam-tecnico .blueprint{background-image:linear-gradient(#d7dee6 1px,transparent 1px),linear-gradient(90deg,#d7dee6 1px,transparent 1px);background-size:26px 26px}
.fam-tecnico .card{border-radius:2px;border:1px solid #c9d3dd}
.fam-tecnico .btn{border-radius:2px}
.fam-tecnico .specrow{display:flex;justify-content:space-between;gap:1rem;border-bottom:1px solid #c9d3dd;padding:.7rem 0;font-size:.95rem}
.fam-tecnico .specrow b{color:var(--p);font-family:ui-monospace,monospace;font-size:.85rem}
.fam-editoriale .cols{columns:2;column-gap:2.4rem}
.fam-editoriale .cols p:first-child::first-letter{font-family:var(--fh);font-size:3.2em;float:left;line-height:.85;padding-right:.12em;color:var(--p)}
.fam-editoriale .pullquote{font-family:var(--fh);font-size:clamp(1.3rem,3.5vw,1.7rem);border-left:3px solid var(--a);padding-left:1.2rem;margin:1.6rem 0;color:var(--p)}
.fam-editoriale .card{border-radius:0;border:0;border-top:2px solid var(--ink)}
.fam-editoriale .btn{border-radius:0}
@media(max-width:760px){.fam-editoriale .cols{columns:1}}
.fam-mediterraneo .card{border-radius:120px 120px 14px 14px}
.fam-mediterraneo .card img{border-radius:120px 120px 0 0}
.fam-mediterraneo .btn{border-radius:999px 999px 999px 8px}
.fam-mediterraneo .tile{height:16px;background:repeating-conic-gradient(#c08552 0 25%,#f6f1e7 0 50%) 0 0/32px 32px;opacity:.85}
.fam-alpino .card{border-radius:12px}
.fam-alpino .pathsteps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(220px,100%),1fr));gap:1rem;margin-top:1.5rem}
.fam-alpino .pathstep{background:#fff;border-left:4px solid var(--a);padding:1.1rem}
.fam-pietra .card{border-radius:6px;border:1px solid #d8d5c9}
.fam-pietra .btn{border-radius:6px}
.fam-pietra .itin{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:1rem;margin-top:1.5rem}
.fam-pietra .itin .stop{background:#fff;border:1px solid #d8d5c9;padding:1.1rem;position:relative}
.fam-pietra .itin .stop::before{content:attr(data-n);position:absolute;top:-14px;left:14px;background:var(--p);color:#fff;width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:.85rem;font-weight:700}
.fam-mercato .awning{height:22px;background:repeating-linear-gradient(90deg,#7A3B2E 0 34px,#FBF4E3 34px 68px)}
.fam-mercato .tagcard{background:#fffdf4;border:1px solid #e3d3ac;border-radius:6px;padding:1.1rem;position:relative;box-shadow:0 4px 14px rgba(60,45,20,.08)}
.fam-mercato .tagcard::before{content:"";position:absolute;top:10px;right:12px;width:14px;height:14px;border-radius:50%;background:var(--bg);border:2px solid #c2a15c}
.fam-mercato .tagcard img{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:4px;margin-bottom:.8rem}
.fam-mercato .btn{border-radius:6px}
.fam-retro .checker{height:16px;background:repeating-conic-gradient(#38241A 0 25%,#FBF2DF 0 50%) 0 0/24px 24px}
.fam-retro .btn{border-radius:999px;text-transform:uppercase;letter-spacing:.05em}
.fam-retro .card{border-radius:14px;border:2px solid var(--ink)}
.fam-retro .board{background:#2e2a24;color:#f5eedd;border:6px solid #6B3E26;padding:clamp(1.2rem,4vw,2rem)}
.fam-retro .board h3{color:#E8C872;border-bottom-color:#E8C872}
.fam-retro .board .mi .d{color:#cfc6b2}
.fam-retro .board .mi .dots{border-bottom-color:#6b665c}
.fam-lavagna .chalk{background:#33332E;color:#F2EFE3;border:8px solid #5B4A2F;padding:clamp(1.2rem,4vw,2rem)}
.fam-lavagna .chalk h3{color:#E8D9AE;border-bottom-color:#E8D9AE;font-family:Caveat,cursive;font-size:1.6rem}
.fam-lavagna .chalk .mi .d{color:#cfc9b8}
.fam-lavagna .chalk .mi .dots{border-bottom-color:#6b665c}
.fam-lavagna .chalk .mi .n{font-family:Caveat,cursive;font-size:1.35rem;font-weight:600}
.fam-lavagna .card{border-radius:8px}
.fam-storico .card{border-radius:0;border:6px solid #fff;box-shadow:0 8px 24px rgba(60,45,20,.16)}
.fam-storico .card img{filter:sepia(.25)}
.fam-storico .timeline{margin-top:1.6rem;border-left:2px solid var(--a);padding-left:1.4rem;display:grid;gap:1.2rem}
.fam-storico .timeline div{position:relative}
.fam-storico .timeline div::before{content:"";position:absolute;left:-1.72rem;top:.35rem;width:12px;height:12px;border-radius:50%;background:var(--a)}
.fam-storico .timeline b{color:var(--p);font-family:var(--fh)}
.fam-storico .btn{border-radius:0}
.fam-deco .card{border-radius:0;border:1px solid var(--a);outline:1px solid var(--a);outline-offset:4px}
.fam-deco .btn{border-radius:0;text-transform:uppercase;letter-spacing:.1em;font-size:.88rem}
.fam-deco .decoline{height:10px;background:linear-gradient(90deg,transparent,var(--a) 20%,var(--a) 80%,transparent);opacity:.7}
.fam-deco h2{text-align:center}
.fam-deco .kicker{text-align:center;display:block}
.fam-casa .gallery{overflow:hidden;padding:.7rem .4rem}
.fam-casa .gallery button{background:#fff;padding:.55rem .55rem 1.6rem;box-shadow:0 10px 26px rgba(60,45,20,.18)}
.fam-casa .gallery button:nth-child(odd){transform:rotate(-2deg)}
.fam-casa .gallery button:nth-child(even){transform:rotate(2deg)}
.fam-casa .card{border-radius:16px}
.fam-casa .btn{border-radius:999px}
.fam-spiaggia .card{border-radius:24px}
.fam-spiaggia .btn{border-radius:999px}
.fam-spiaggia .gallery button{border-radius:120px 120px 16px 16px}
.fam-spiaggia .gallery img{border-radius:120px 120px 16px 16px}
.fam-nautico .ticket{background:#fff;border:1.5px solid #d8cfb8;display:flex;flex-direction:column;position:relative}
.fam-nautico .ticket img{width:100%;aspect-ratio:16/9;object-fit:cover}
.fam-nautico .ticket .b{padding:1.05rem 1.15rem 1.25rem;border-top:2px dashed #c9bfa5}
.fam-nautico .ticket h3{color:var(--p);text-transform:uppercase;letter-spacing:.04em;font-size:1.05rem}
.fam-nautico .ticket p{color:#57534c;font-size:.95rem;margin:0}
.fam-nautico .ticket .meta{margin-top:.6rem;font-size:.85rem;color:var(--a);font-weight:700;text-transform:uppercase;letter-spacing:.05em}
.fam-nautico .rope{height:8px;background:repeating-linear-gradient(45deg,#B4654A 0 10px,#F4EFE3 10px 20px,#1F3A4D 20px 30px)}
.fam-nautico .btn{border-radius:4px;text-transform:uppercase;letter-spacing:.05em}
.fam-boutique .asym{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr));gap:1.2rem;margin-top:1.5rem}
.fam-boutique .asym .card:nth-child(2){transform:translateY(18px)}
.fam-boutique .card{border:0;border-radius:0}
.fam-boutique .card img{aspect-ratio:3/4}
.fam-boutique .btn{border-radius:0;text-transform:uppercase;letter-spacing:.12em;font-size:.85rem}
.fam-boutique .vert{writing-mode:vertical-rl;font-family:var(--fh);letter-spacing:.3em;text-transform:uppercase;color:var(--a);font-size:.8rem}
@media(max-width:760px){.fam-boutique .asym .card:nth-child(2){transform:none}}
"""

DIVIDERS = {
 "gingham": '<div class="gingham" aria-hidden="true"></div>',
 "pole": '<div class="pole" aria-hidden="true"></div>',
 "awning": '<div class="awning" aria-hidden="true"></div>',
 "checker": '<div class="checker" aria-hidden="true"></div>',
 "tile": '<div class="tile" aria-hidden="true"></div>',
 "rope": '<div class="rope" aria-hidden="true"></div>',
 "deco": '<div class="decoline" aria-hidden="true"></div>',
 "line": '<div class="wrap" aria-hidden="true"><div style="height:1px;background:#ddd6c8"></div></div>',
 "wave": '<svg class="divider" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0,30 C240,60 480,0 720,30 C960,60 1200,0 1440,30 L1440,60 L0,60 Z" fill="#2E6B74" opacity="0.16"/></svg>',
 "mountain": '<svg class="divider" viewBox="0 0 1440 70" preserveAspectRatio="none" aria-hidden="true"><path d="M0,70 L180,25 L320,55 L520,10 L700,50 L900,18 L1080,52 L1260,28 L1440,60 L1440,70 Z" fill="#4A6741" opacity="0.18"/></svg>',
 "leaf": '<svg class="divider" viewBox="0 0 1440 40" preserveAspectRatio="none" aria-hidden="true"><path d="M0,20 Q120,0 240,20 T480,20 T720,20 T960,20 T1200,20 T1440,20" fill="none" stroke="#8FA382" stroke-width="3"/></svg>',
 "contour": '<svg class="divider" viewBox="0 0 1440 50" preserveAspectRatio="none" aria-hidden="true"><path d="M0,25 C200,5 400,45 600,25 C800,5 1000,45 1200,25 C1300,15 1380,20 1440,25" fill="none" stroke="#C2A15C" stroke-width="2"/><path d="M0,38 C200,18 400,58 600,38 C800,18 1000,58 1200,38 C1300,28 1380,33 1440,38" fill="none" stroke="#2E5E4E" stroke-width="2" opacity=".5"/></svg>',
 "grid": '<div class="blueprint" style="height:26px" aria-hidden="true"></div>',
 "none": "",
}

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
  if(kind==='quote'){lines.push('Richiesta: '+(get('service')||''),'Dettagli: '+(get('details')||''),'Nome: '+(get('name')||''));}
  if(kind==='boat'){lines.push('Barca/servizio: '+(get('service')||''),'Data: '+(get('day')||'da definire'),'Durata: '+(get('dur')||''),'Persone: '+(get('guests')||''));}
  if(kind==='table'){lines.push('Vorrei prenotare un tavolo.','Data: '+(get('day')||'da definire'),'Persone: '+(get('guests')||''),'Nome: '+(get('name')||''));}
  const txt=encodeURIComponent(lines.join('\\n'));
  if(wa){window.open('https://wa.me/'+wa+'?text='+txt,'_blank');}
  else if(mail){window.location.href='mailto:'+mail+'?subject='+encodeURIComponent('Richiesta da '+biz)+'&body='+txt;}
  else{window.location.href='tel:+'+f.dataset.tel;}
}
"""

NAV = {
 "trattoria":[("chi-siamo","Chi siamo","About"),("menu","Menu","Menu"),("prenota","Prenota","Book"),("contatti","Contatti","Contact")],
 "stay":[("chi-siamo","Chi siamo","About"),("camere","Soggiorno","Stay"),("prenota","Prenota","Book"),("contatti","Contatti","Contact")],
 "beauty":[("chi-siamo","Chi siamo","About"),("servizi","Servizi","Services"),("prenota","Appuntamenti","Book"),("contatti","Contatti","Contact")],
 "shop":[("chi-siamo","Chi siamo","About"),("prodotti","Prodotti","Products"),("prenota","Ordina","Order"),("contatti","Contatti","Contact")],
 "services":[("chi-siamo","Chi siamo","About"),("servizi","Servizi","Services"),("prenota","Preventivo","Quote"),("contatti","Contatti","Contact")],
 "boats":[("chi-siamo","Chi siamo","About"),("barche","Barche","Boats"),("prenota","Prenota","Book"),("contatti","Contatti","Contact")],
}

def header(b):
    ls = "".join(f'<a class="nl i18n" href="#{i}" data-en="{en}">{it}</a>' for i,it,en in NAV[b['arch']])
    return f"""<header><div class="wrap nav">
<a class="logo" href="#top">{esc(b['name'])}</a>
<nav class="links">{ls}
<span class="lang"><button data-lang="it" class="on">IT</button><button data-lang="en">EN</button></span>
<a class="btn" href="tel:+{b['tel']}">📞 <span class="i18n" data-en="Call">Chiama</span></a>
</nav></div></header>"""

def hero(b, sp):
    wa = wa_digits(b['tel'])
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{b['name']} {b['addr']}")
    style = sp['hero']
    ghost = style == 'full'
    second = (f'<a class="btn {"ghostw" if ghost else "alt"}" href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa
              else f'<a class="btn {"ghostw" if ghost else "alt"}" href="{maps}" target="_blank" rel="noopener"><span class="i18n" data-en="Directions">Indicazioni</span></a>')
    main_btn = f'<a class="btn {"light" if ghost else ""}" href="#prenota">{esc(b["cta"])}</a>'
    badges = "".join(f"<span>{esc(x)}</span>" for x in b.get('badges',[]))
    head = f"""<div class="zone">{esc(b['cat'])} · {esc(b['zone'])}</div>
<h1>{esc(b['name'])}</h1>
<p class="tag i18n" data-en="{esc(b['tag_en'])}">{esc(b['tag'])}</p>"""
    if style == 'full':
        return f"""<div class="hero full" id="top"><img class="bgimg" src="{img(b['img'])}" alt="{esc(b['name'])}">
<div class="wrap in">{head}<div class="cta">{main_btn}{second}</div><div class="badges">{badges}</div></div></div>"""
    if style == 'poster':
        return f"""<div class="hero poster" id="top"><div class="wrap in"><div class="frame">{head}
<div class="cta">{main_btn}{second}</div><div class="badges">{badges}</div>
<div class="posterimg"><img src="{img(b['img'],1200)}" alt="{esc(b['name'])}"></div></div></div></div>"""
    if style == 'editorial':
        return f"""<div class="hero editorial" id="top"><div class="wrap in">{head}
<div class="cta">{main_btn}{second}</div>
<div class="edimg"><img src="{img(b['img'],1600)}" alt="{esc(b['name'])}"></div></div></div>"""
    if style == 'minimal':
        return f"""<div class="hero minimal" id="top"><div class="wrap in">{head}<div class="rule"></div>
<div class="cta">{main_btn}{second}</div>
<div class="strip"><img src="{img(b['img'],1600)}" alt="{esc(b['name'])}"></div></div></div>"""
    if style == 'polaroid':
        return f"""<div class="hero polaroid" id="top"><div class="wrap in">
<div>{head}<p class="hand">Benvenuti a casa nostra!</p><div class="cta">{main_btn}{second}</div><div class="chips">{badges}</div></div>
<figure class="pol" style="margin:0"><img src="{img(b['img'],1000)}" alt="{esc(b['name'])}"><figcaption>{esc(b['name'])} · {esc(b['zone'])}</figcaption></figure>
</div></div>"""
    # split / arch
    return f"""<div class="hero split {style}" id="top"><div class="wrap in">
<div>{head}<div class="cta">{main_btn}{second}</div><div class="chips">{badges}</div></div>
<div class="ph"><img src="{img(b['img'],1200)}" alt="{esc(b['name'])}"></div>
</div></div>"""

def stats_html(b, sp):
    st = b['stats']
    style = sp['stats']
    if style == 'stamps':
        inner = "".join(f'<span class="stamp"><span><b>{esc(x)}</b><br>{esc(y)}</span></span>' for x,y in st)
        return f'<div style="display:flex;gap:1rem;flex-wrap:wrap;margin-top:1.6rem">{inner}</div>'
    if style == 'patches':
        inner = "".join(f'<span class="patch"><b>{esc(x)}</b><span>{esc(y)}</span></span>' for x,y in st)
        return f'<div style="display:flex;flex-wrap:wrap;margin-top:1.4rem">{inner}</div>'
    if style == 'quote':
        x,y = st[0]
        rest = " · ".join(f"{esc(a)} {esc(c)}" for a,c in st[1:])
        return f'<div class="pullquote">“{esc(x)}” — {esc(y)}<div style="font-size:.95rem;color:#6b665c;margin-top:.4rem">{rest}</div></div>'
    # inline
    inner = "".join(f'<div class="stat"><b>{esc(x)}</b><span>{esc(y)}</span></div>' for x,y in st)
    return f'<div class="stats">{inner}</div>'

def about_sec(b, sp, alt=False):
    fam = sp['fam']
    if fam == 'editoriale':
        return f"""<section id="chi-siamo"><div class="wrap">
<div class="kicker i18n" data-en="About us">Chi siamo</div>
<h2>{esc(b.get('about_title','Benvenuti'))}</h2>
<div class="cols"><p>{esc(b['about'])}</p><p>{esc(b.get('about2',''))}</p></div>
</div></section>"""
    if fam == 'storico':
        tl = [("Le origini","Una trattoria storica nel cuore di Menaggio, conosciuta da generazioni."),("Oggi","Cucina italiana e pizza, con la stessa accoglienza di sempre."),("Il nuovo sito","Menu aggiornato e prenotazione online, all'altezza della nostra storia.")]
        items = "".join(f"<div><b>{esc(t)}</b><p>{esc(d)}</p></div>" for t,d in tl)
        return f"""<section id="chi-siamo" class="alt"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="About us">Chi siamo</div>
<h2>{esc(b.get('about_title','Benvenuti'))}</h2>
<p class="lead">{esc(b['about'])}</p><div class="timeline">{items}</div></div>
<div class="ph"><img src="{img(b['img2'],1000)}" alt="{esc(b['name'])}" loading="lazy"></div>
</div></section>"""
    if fam == 'alpino':
        steps = [("Si sale","In auto o a piedi, tra i sentieri sopra Claino con Osteno."),("Si arriva","La vista sul lago di Lugano ripaga il viaggio."),("Si mangia","Cucina lombarda ed emiliana con i prodotti dell'azienda.")]
        items = "".join(f'<div class="pathstep"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t,d in steps)
        return f"""<section id="chi-siamo"><div class="wrap">
<div class="kicker i18n" data-en="About us">Chi siamo</div>
<h2>{esc(b.get('about_title','Benvenuti'))}</h2>
<p class="lead">{esc(b['about'])}</p><p>{esc(b.get('about2',''))}</p>
<div class="pathsteps">{items}</div>
</div></section>"""
    if fam == 'pietra':
        stops = [("Santuario della Caravina","Il santuario mariano a pochi passi dal ristoro."),("Villa Fogazzaro","La villa del romanzo, sul lago a Oria."),("La nostra terrazza","La sosta con vista, prima o dopo la visita.")]
        items = "".join(f'<div class="stop" data-n="{i+1}"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i,(t,d) in enumerate(stops))
        return f"""<section id="chi-siamo" class="alt"><div class="wrap">
<div class="kicker i18n" data-en="About us">Chi siamo</div>
<h2>{esc(b.get('about_title','Benvenuti'))}</h2>
<p class="lead">{esc(b['about'])}</p><p>{esc(b.get('about2',''))}</p>
<div class="itin">{items}</div>
</div></section>"""
    return f"""<section id="chi-siamo" class="{'alt' if alt else ''}"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="About us">Chi siamo</div>
<h2>{esc(b.get('about_title','Benvenuti'))}</h2>
<p class="lead">{esc(b['about'])}</p>
<p>{esc(b.get('about2',''))}</p></div>
<div class="ph"><img src="{img(b['img2'],1000)}" alt="{esc(b['name'])}" loading="lazy"></div>
</div></section>"""

def menu_html(b, sp):
    style = sp['menu']
    cats = b['menu']
    if style == 'day':
        whens = ["Mattina","Mezzogiorno","Sera"]
        blocks = ""
        for i,(cat, items) in enumerate(cats):
            rows = "".join(f'<div class="mi"><span class="n">{esc(n)}<span class="d">{esc(d)}</span></span><span class="dots"></span></div>' for n,d in items)
            blocks += f'<div class="daystep"><div class="when">{whens[i] if i < len(whens) else ""}</div><h3>{esc(cat)}</h3>{rows}</div>'
        return f'<div class="daysteps">{blocks}</div>'
    inner = ""
    for cat, items in cats:
        rows = "".join(f'<div class="mi"><span class="n">{esc(n)}<span class="d">{esc(d)}</span></span><span class="dots"></span></div>' for n,d in items)
        inner += f"<div><h3>{esc(cat)}</h3>{rows}</div>"
    if style == 'chalk':
        return f'<div class="chalk"><div class="menu" style="margin-top:0">{inner}</div></div>'
    if style == 'board':
        return f'<div class="board"><div class="menu" style="margin-top:0">{inner}</div></div>'
    if style == 'poster':
        return f'<div style="max-width:640px;margin:1.4rem auto 0;text-align:center"><div class="menu" style="grid-template-columns:1fr;text-align:left">{inner}</div></div>'
    if style == 'cards':
        cards = ""
        for cat, items in cats:
            rows = "".join(f'<div class="mi"><span class="n">{esc(n)}<span class="d">{esc(d)}</span></span><span class="dots"></span></div>' for n,d in items)
            cards += f'<div class="card"><div class="b"><h3>{esc(cat)}</h3>{rows}</div></div>'
        return f'<div class="cards">{cards}</div>'
    return f'<div class="menu">{inner}</div>'

def form_attrs(b, fid):
    wa = wa_digits(b['tel']) or ""
    return f'id="{fid}" data-biz="{esc(b["name"])}" data-wa="{wa}" data-mail="{b.get("email") or ""}" data-tel="{b["tel"]}"'

def booking_block(b, sp, kind):
    if kind == 'table':
        form = f"""<form {form_attrs(b,'f-table')} onsubmit="event.preventDefault();sendForm('f-table','table')">
<label class="i18n" data-en="Day">Giorno</label><input type="date" name="day">
<div class="row"><div><label class="i18n" data-en="Guests">Persone</label><select name="guests"><option>2</option><option>3</option><option>4</option><option>5</option><option>6+</option></select></div>
<div><label class="i18n" data-en="Name">Nome</label><input type="text" name="name" placeholder="Il tuo nome"></div></div>
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form>"""
        title, lead = ("Prenota il tuo tavolo", "Invia la richiesta in un tocco: arriva direttamente a noi, senza intermediari.")
    elif kind == 'appt':
        opts = "".join(f"<option>{esc(n)}</option>" for n,_ in b['services'])
        form = f"""<form {form_attrs(b,'f-appt')} onsubmit="event.preventDefault();sendForm('f-appt','appt')">
<label class="i18n" data-en="Service">Servizio</label><select name="service">{opts}</select>
<div class="row"><div><label class="i18n" data-en="Preferred day">Giorno preferito</label><input type="date" name="day"></div>
<div><label class="i18n" data-en="Name">Nome</label><input type="text" name="name" placeholder="Il tuo nome"></div></div>
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form>"""
        title, lead = ("Prenota il tuo appuntamento", "Scegli il servizio e un giorno: ti confermiamo noi l'orario.")
    elif kind == 'quote':
        opts = "".join(f"<option>{esc(t)}</option>" for t,_ in b['services'])
        form = f"""<form {form_attrs(b,'f-quote')} onsubmit="event.preventDefault();sendForm('f-quote','quote')">
<label class="i18n" data-en="Type of job">Tipo di lavoro</label><select name="service">{opts}</select>
<label class="i18n" data-en="Details">Dettagli</label><textarea name="details" rows="3" placeholder="Dove, cosa, urgenze…"></textarea>
<label class="i18n" data-en="Name">Nome</label><input type="text" name="name" placeholder="Il tuo nome">
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form>"""
        title, lead = ("Richiedi un preventivo", "Raccontaci cosa ti serve: ti richiamiamo con una proposta chiara.")
    elif kind == 'order':
        opts = "".join(f"<option>{esc(t)}</option>" for t,_,_,_ in b['products'])
        form = f"""<form {form_attrs(b,'f-order')} onsubmit="event.preventDefault();sendForm('f-order','quote')">
<label class="i18n" data-en="What do you need?">Cosa ti serve?</label><select name="service">{opts}</select>
<label class="i18n" data-en="Details">Dettagli</label><textarea name="details" rows="3" placeholder="Quantità, occasione, preferenze…"></textarea>
<label class="i18n" data-en="Name">Nome</label><input type="text" name="name" placeholder="Il tuo nome">
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form>"""
        title, lead = (b.get('order_title','Ordina e ritira'), b.get('order_text',''))
    elif kind == 'boat':
        opts = "".join(f"<option>{esc(t)}</option>" for t,_,_,_ in b['boats'])
        form = f"""<form {form_attrs(b,'f-boat')} onsubmit="event.preventDefault();sendForm('f-boat','boat')">
<label class="i18n" data-en="Boat / service">Barca / servizio</label><select name="service">{opts}</select>
<div class="row"><div><label class="i18n" data-en="Day">Giorno</label><input type="date" name="day"></div>
<div><label class="i18n" data-en="Duration">Durata</label><select name="dur"><option>2 ore</option><option>Mezza giornata</option><option>Giornata intera</option></select></div></div>
<label class="i18n" data-en="People">Persone</label><select name="guests"><option>2</option><option>3</option><option>4</option><option>5</option><option>6+</option></select>
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form>"""
        title, lead = ("Prenota la tua barca", "Scegli barca, giorno e durata: ti confermiamo subito la disponibilità.")
    else:  # stay
        form = f"""<form {form_attrs(b,'f-stay2')} onsubmit="event.preventDefault();sendForm('f-stay2','stay')">
<div class="row"><div><label class="i18n" data-en="Check-in">Arrivo</label><input type="date" name="in"></div>
<div><label class="i18n" data-en="Check-out">Partenza</label><input type="date" name="out"></div></div>
<label class="i18n" data-en="Guests">Ospiti</label><select name="guests"><option>2</option><option>3</option><option>4</option><option>5+</option></select>
<div class="cta"><button class="btn" type="submit">{esc(b['cta'])}</button></div></form>"""
        title, lead = ("Prenota diretto, senza commissioni", "Prenotare da questo sito significa parlare direttamente con noi: condizioni migliori e consigli su misura.")
    return f"""<section class="alt" id="prenota"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="Book">Prenota</div>
<h2>{esc(title)}</h2><p class="lead">{esc(lead)}</p></div>
<div class="formcard">{form}</div>
</div></section>"""

def main_sec(b, sp):
    arch = b['arch']
    if arch == 'trattoria':
        cards = "".join(f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d,k in b['cards'])
        return f"""<section class="alt" id="menu"><div class="wrap">
<div class="kicker i18n" data-en="Menu">Il menu</div>
<h2 class="i18n" data-en="From our kitchen">Dalla nostra cucina</h2>
<p class="lead">{esc(b.get('menu_intro',''))}</p>
{menu_html(b, sp)}
<p class="note i18n" data-en="Demo menu: dishes and prices will be finalised with the owner.">Menu dimostrativo: piatti e prezzi definitivi saranno concordati con il titolare.</p>
</div></section>
<section><div class="wrap">
<div class="kicker i18n" data-en="Why choose us">Perché sceglierci</div>
<h2>{esc(b.get('why_title','Un posto da ricordare'))}</h2>
<div class="cards">{cards}</div>{stats_html(b, sp)}
</div></section>
{booking_block(b, sp, 'table')}"""
    if arch == 'stay':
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
{stats_html(b, sp)}
</div></section>
<section class="alt"><div class="wrap">
<div class="kicker i18n" data-en="Around here">Nei dintorni</div>
<h2 class="i18n" data-en="Things to do nearby">Cosa fare nei dintorni</h2>
<div class="cards">{near}</div>
</div></section>
{booking_block(b, sp, 'stay')}"""
    if arch == 'beauty':
        if sp['menu'] == 'rows':
            rows = "".join(f'<div class="mi"><span class="n">{esc(n)}<span class="d">{esc(d)}</span></span><span class="dots"></span><span class="i18n" data-en="by appointment">su appuntamento</span></div>' for n,d in b['services'])
            body = f'<div class="menu"><div>{rows}</div></div>'
        else:
            body = ""
        cards = "".join(f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d,k in b['cards'])
        return f"""<section class="alt" id="servizi"><div class="wrap">
<div class="kicker i18n" data-en="Services">Servizi</div>
<h2>{esc(b.get('services_title','I nostri trattamenti'))}</h2>
{body}
<p class="note i18n" data-en="Demo list: services and prices will be finalised with the owner.">Elenco dimostrativo: servizi e prezzi saranno concordati con il titolare.</p>
</div></section>
<section><div class="wrap">
<div class="kicker i18n" data-en="Why choose us">Perché sceglierci</div>
<h2>{esc(b.get('why_title','Cura e attenzione'))}</h2>
<div class="cards">{cards}</div>{stats_html(b, sp)}
</div></section>
{booking_block(b, sp, 'appt')}"""
    if arch == 'shop':
        if sp['menu'] == 'tags':
            cards = "".join(f'<div class="tagcard"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="meta">{esc(m)}</p></div>' for t,d,k,m in b['products'])
            grid = f'<div class="cards">{cards}</div>'
        elif sp['menu'] == 'asym':
            cards = "".join(f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="meta">{esc(m)}</p></div></div>' for t,d,k,m in b['products'])
            grid = f'<div style="display:flex;gap:1.2rem"><div class="vert">Nuova collezione</div><div class="asym" style="flex:1;margin-top:0">{cards}</div></div>'
        else:
            cards = "".join(f'<div class="card"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="meta">{esc(m)}</p></div></div>' for t,d,k,m in b['products'])
            grid = f'<div class="cards">{cards}</div>'
        chips = "".join(f"<span>{esc(x)}</span>" for x in b.get('chips',[]))
        return f"""<section class="alt" id="prodotti"><div class="wrap">
<div class="kicker i18n" data-en="Selection">La selezione</div>
<h2>{esc(b.get('products_title','I nostri prodotti'))}</h2>
<div class="chips">{chips}</div>
{grid}
<p class="note i18n" data-en="Demo showcase: products and prices will be finalised with the owner.">Vetrina dimostrativa: prodotti e prezzi saranno concordati con il titolare.</p>
{stats_html(b, sp)}
</div></section>
{booking_block(b, sp, 'order')}"""
    if arch == 'services':
        specs = "".join(f'<div class="specrow"><span>{esc(t)} — {esc(d)}</span><b>SERVIZIO</b></div>' for t,d in b['services'])
        steps = "".join(f'<div class="step"><div class="num">{i+1}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i,(t,d) in enumerate(b['steps']))
        return f"""<section class="alt blueprint" id="servizi"><div class="wrap">
<div class="kicker i18n" data-en="Services">Servizi</div>
<h2>{esc(b.get('services_title','Cosa facciamo'))}</h2>
<div style="background:#fff;border:1px solid #c9d3dd;padding:1.2rem 1.4rem;margin-top:1.4rem">{specs}</div>
{stats_html(b, sp)}
</div></section>
<section><div class="wrap">
<div class="kicker i18n" data-en="How it works">Come funziona</div>
<h2 class="i18n" data-en="From request to finished job">Dalla richiesta al lavoro finito</h2>
<div class="steps">{steps}</div>
</div></section>
{booking_block(b, sp, 'quote')}"""
    # boats
    tickets = "".join(f'<div class="ticket"><img src="{img(k,800)}" alt="{esc(t)}" loading="lazy"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p><p class="meta">{esc(m)}</p></div></div>' for t,d,k,m in b['boats'])
    near = "".join(f'<div class="card"><div class="b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t,d in b.get('nearby',[]))
    return f"""<section class="alt" id="barche"><div class="wrap">
<div class="kicker i18n" data-en="Fleet">La flotta</div>
<h2>{esc(b.get('boats_title','Le nostre barche'))}</h2>
<div class="cards">{tickets}</div>
<p class="note i18n" data-en="Demo fleet: boats and rates will be finalised with the owner.">Flotta dimostrativa: barche e tariffe saranno concordate con il titolare.</p>
{stats_html(b, sp)}
</div></section>
<section><div class="wrap">
<div class="kicker i18n" data-en="Itineraries">Itinerari</div>
<h2 class="i18n" data-en="Where to go by boat">Dove andare in barca</h2>
<div class="cards">{near}</div>
</div></section>
{booking_block(b, sp, 'boat')}"""

def gallery_sec(b, sp):
    g = b.get('gallery',[])
    if not g: return ""
    btns = "".join(f'<button data-full="{img(k,1400)}" aria-label="Foto {i+1}"><img src="{img(k,700)}" alt="{esc(b["name"])} — foto {i+1}" loading="lazy"></button>' for i,k in enumerate(g))
    return f"""<section><div class="wrap">
<div class="kicker i18n" data-en="Gallery">Galleria</div>
<h2 class="i18n" data-en="A look inside">Uno sguardo dentro</h2>
<div class="gallery">{btns}</div>
<p class="note i18n" data-en="Stock photos for this preview: real photos will be added with the owner.">Foto di repertorio per questa anteprima: le foto reali saranno aggiunte con il titolare.</p>
</div></section>"""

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

def site_html(b):
    sp = SPEC[b['slug']]
    p,a,bg,ink = sp['pal']
    fh, fb = FONTS3[sp['font']]
    ld = {"@context":"https://schema.org","@type":"LocalBusiness","name":b['name'],"description":b['tag'],"telephone":b['phone'],"address":b['addr']}
    if b.get('email'): ld["email"] = b['email']
    secs = {"about": about_sec(b, sp), "main": main_sec(b, sp), "gallery": gallery_sec(b, sp), "faq": faq_sec(b), "contact": contact_sec(b)}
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
<style>:root{{--p:{p};--a:{a};--bg:{bg};--ink:{ink};--fh:'{fh}',Georgia,serif;--fb:'{fb}',system-ui,sans-serif}}{BASE}{FAM_CSS}</style>
</head>
<body class="fam-{sp['fam']}">
<div class="ribbon">✨ <b>Anteprima gratuita</b> preparata da Mattia per {esc(b['name'])} — contenuti e foto da confermare con il titolare</div>
{header(b)}
{hero(b, sp)}
{DIVIDERS[sp['divider']]}
{body_secs}
{footer(b)}
</body>
</html>
"""

HUB_CSS = """
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,sans-serif;color:#2b2620;background:#f6f2ea;line-height:1.6;overflow-x:hidden}
.wrap{max-width:1120px;margin:0 auto;padding:0 clamp(16px,4vw,28px)}
.hero{background:linear-gradient(160deg,#2F4A34,#3E5F43 60%,#5A7A52);color:#fff;padding:clamp(2.6rem,8vw,4.5rem) 0}
.hero h1{font-family:Fraunces,Georgia,serif;font-size:clamp(1.9rem,6.5vw,3.2rem);margin:.4rem 0;line-height:1.12}
.zone{text-transform:uppercase;letter-spacing:.16em;font-size:.75rem;color:#E3C878;font-weight:700}
.hero p{max-width:42rem;font-size:1.05rem}
.filters{display:flex;gap:.5rem;flex-wrap:wrap;margin:1.6rem 0 .4rem}
.filters button{border:1px solid #ddd6c8;background:#fff;border-radius:999px;padding:.55rem 1rem;cursor:pointer;font:inherit;font-size:.92rem;min-height:44px}
.filters button.on{background:#2F4A34;color:#fff;border-color:#2F4A34}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:1rem;padding:1.2rem 0 3rem}
.card{background:#fff;border-radius:14px;overflow:hidden;border:1px solid #eee5d5;box-shadow:0 5px 18px rgba(60,45,20,.06);display:flex;flex-direction:column}
.card img{width:100%;aspect-ratio:16/10;object-fit:cover}
.card .b{padding:1rem 1.1rem 1.2rem;display:flex;flex-direction:column;gap:.35rem;flex:1}
.card h2{font-family:Fraunces,Georgia,serif;font-size:1.15rem;margin:0;color:#2F4A34}
.meta{color:#6b665c;font-size:.88rem}
.tagline{color:#4a4640;font-size:.95rem;flex:1}
.card a.btn{margin-top:.6rem;text-align:center;background:#2F4A34;color:#fff;text-decoration:none;padding:.7rem;border-radius:999px;font-weight:600;min-height:48px;display:flex;align-items:center;justify-content:center}
.note{background:#fff;border:1px solid #eee5d5;border-radius:14px;padding:1.2rem 1.4rem;margin-bottom:3rem}
footer{background:#1c1c1c;color:#ccc;padding:2rem 0;font-size:.9rem}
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
<meta name="description" content="21 anteprime di siti personalizzati per le aziende di Porlezza, Menaggio, Valsolda e Lago di Como: ogni azienda con la sua grafica, prenotazioni dirette, responsive su ogni telefono.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{HUB_CSS}</style>
</head>
<body>
<div class="hero"><div class="wrap">
<div class="zone">Porlezza · Menaggio · Valsolda · Lago di Como</div>
<h1>Siti pronti per le aziende della zona</h1>
<p>21 anteprime personalizzate per le attività con priorità Alta: chi non ha ancora un sito e chi ce l'ha da rifare. Ogni azienda ha una grafica sua — l'osteria con la tovaglia a quadretti, il salone in stile barber, l'hotel in stile déco, il noleggio barche con i biglietti, il B&amp;B con le polaroid — colori naturali e layout pensati per la sua categoria, con prenotazioni dirette e responsive su ogni telefono. Contenuti dimostrativi da confermare, contatti reali, foto di repertorio da sostituire con quelle dell'attività.</p>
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

def main():
    assert len(B) == 21 and set(SPEC) == {b['slug'] for b in B}
    for b in B:
        d = os.path.join(OUT, "siti", b['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(site_html(b))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(hub_html())
    print("OK: 21 siti v3 (grafiche diverse) + hub")

if __name__ == "__main__":
    main()
