#!/usr/bin/env python3
# Genera i siti dimostrativi personalizzati per le 21 aziende priorita Alta
# + indice, README e dati (CSV/JSON) per la repo 1mattia/siti-dintorni.
import ast, csv, html, io, json, os, re, urllib.parse

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = SRC  # i file generati vivono nella root della repo locale

IMG = {
 "lago_paese":"photo-1516483638261-f4dbaf036963",
 "lago_montagne":"photo-1501785888041-af3ef285b470",
 "ristorante":"photo-1517248135467-4c7edcad34c4",
 "pizza":"photo-1513104890138-7c749659a591",
 "pasta":"photo-1551183053-bf91a1d81141",
 "salone":"photo-1560066984-138dadb4c035",
 "spa":"photo-1544161515-4ab6ce6db874",
 "campeggio":"photo-1504280390367-361c6d9f38f4",
 "elettricista":"photo-1621905251189-08b45d6a269e",
 "camera_bb":"photo-1590490360182-c33d57733427",
 "hotel":"photo-1566073771259-6a8506099945",
 "spiaggia":"photo-1507525428034-b723cf961d3e",
 "barca":"photo-1567899378494-47b22a2ae96a",
 "boutique":"photo-1441986300917-64674bd600d8",
 "agriturismo":"photo-1500076656116-558758c991c1",
 "formaggi":"photo-1486297678162-eb2a19b0a32d",
 "burger":"photo-1571091718767-18b5b1457add",
 "caffe":"photo-1554118811-1e0d58224f24",
 "zuppa":"photo-1547592180-85f173990554",
 "pesce":"photo-1535140728325-a4d3707eee61",
 "terrazza":"photo-1414235077428-338989a2e8c0",
 "vino":"photo-1510812431401-41d2bd2722f3",
}
def img(key, w=1600):
    return f"https://images.unsplash.com/{IMG[key]}?q=80&w={w}&auto=format&fit=crop"

# slug, nome, categoria, zona, indirizzo, telefono display, telefono intl digits, email o None,
# palette (primario, accento), hero, about_img, tipo (nuovo|rifacimento), top10 (0=no),
# tagline_it, tagline_en, about, servizi[(t,d)], highlights[(big,small)], cta_label
S = [
("sapori-in-centro","Sapori in Centro","Ristorante · Pizzeria · Bar","Porlezza","Via Giuseppe Garibaldi 49, 22018 Porlezza (CO)","+39 0344 040453","390344040453",None,("#7A1F1F","#E0A458"),"pizza","ristorante","nuovo",1,
 "Pizza, cucina e aperitivo nel cuore di Porlezza","Pizza, kitchen and aperitivo in the heart of Porlezza",
 "In pieno centro a Porlezza, Sapori in Centro è il punto di riferimento per chi vuole mangiare bene senza allontanarsi dal lago: pizza, cucina e bar dalla mattina alla sera. Con questo sito il menu si consulta dal telefono e il tavolo si prenota in un tocco.",
 [("Pizza e cucina","Le nostre pizze e i piatti del giorno, con menu sempre aggiornato online."),("Aperitivo","Spritz e stuzzichini per chiudere la giornata in centro."),("Asporto","Ordina e passa a ritirare: chiama o scrivi, pensiamo noi al resto."),("Prenota il tavolo","Un tocco per chiamare o scrivere: niente attese, niente intermediari.")],
 [("698+","recensioni online"),("Centro","di Porlezza"),("Menu","sempre online")],"Prenota un tavolo"),
("crotto-campo","Crotto Campo","Ristorante · Pizzeria","Valsolda · Loggio","Via dei Dossi 6, 22010 Valsolda (CO)","+39 0344 1813323","3903441813323","crottocampo25@gmail.com",("#2F5233","#D9B166"),"terrazza","pasta","nuovo",2,
 "Il crotto rinnovato, tra bosco e lago di Lugano","The renewed crotto, between woods and Lake Lugano",
 "A Loggio, in Valsolda, il Crotto Campo ha riaperto rinnovato nel 2025: cucina e pizza in un'atmosfera da vero crotto, tra verde e tranquillità. Questo sito racconta la nuova gestione e rende menu e prenotazioni immediati.",
 [("Cucina del territorio","Piatti stagionali e sapori delle valli del Ceresio."),("Pizza","Le pizze del Crotto, da gustare in sala o all'aperto."),("Terrazza e bosco","Un angolo fresco e tranquillo a pochi minuti dal lago."),("Eventi e gruppi","Cene di gruppo ed escursionisti benvenuti: prenota in anticipo.")],
 [("2025","locale rinnovato"),("Valsolda","tra bosco e lago"),("Menu","online e aggiornato")],"Prenota un tavolo"),
("de-gusta","De Gusta","Ristorante · Bar","Carlazzo","Via V Alpini 59/C, 22010 Carlazzo (CO)","+39 0344 460074","390344460074","pegasopub@live.it",("#8C5A2B","#2E4057"),"caffe","burger","nuovo",0,
 "Dalla colazione all'aperitivo, tutto il giorno","From breakfast to aperitivo, all day long",
 "A Carlazzo, De Gusta accompagna tutta la giornata: colazione, pranzo e aperitivo in un ambiente giovane e curato. Il sito raccoglie menu e orari in un unico posto, collegato ai canali social del locale.",
 [("Colazione","Caffetteria e dolci per iniziare bene la giornata."),("Pranzo","Piatti del giorno e proposte veloci per la pausa pranzo."),("Aperitivo","Taglieri e drink per il dopolavoro."),("Eventi","Serate e appuntamenti speciali: seguici anche su Instagram.")],
 [("Tutto il giorno","colazione → aperitivo"),("Carlazzo","sulla Porlezza–Menaggio"),("Social","collegati al sito")],"Prenota"),
("armony-by-genny","Armony by Genny","Estetica · Benessere","Porlezza","Via Ceresio 48, 22018 Porlezza (CO)","+39 0344 72337","39034472337",None,("#9B6B8A","#E8CFC0"),"spa","spa","nuovo",9,
 "Nuovo nome, stessa cura: il tuo benessere a Porlezza","New name, same care: your wellbeing in Porlezza",
 "Armony by Genny è il nuovo volto dell'estetica a Porlezza: trattamenti specialistici, consulenza personalizzata e un ambiente pensato per farti sentire bene. Con il sito, servizi e appuntamenti sono a portata di telefono.",
 [("Trattamenti viso","Percorsi personalizzati per ogni tipo di pelle."),("Trattamenti corpo","Benessere e rimodellamento con consulenza dedicata."),("Percorsi su misura","Programmi costruiti insieme, passo dopo passo."),("Appuntamenti","Prenota con un messaggio: ti confermiamo noi l'orario.")],
 [("2026","nuovo rebranding"),("Porlezza","in Via Ceresio"),("Su misura","percorsi personalizzati")],"Prenota un appuntamento"),
("raimondo-hair-diffusion","Raimondo Hair Diffusion","Parrucchiere","Porlezza","Via Ceresio 45, 22018 Porlezza (CO)","+39 0344 71222","39034471222",None,("#1F2A37","#C9A227"),"salone","salone","nuovo",0,
 "Il tuo salone a Porlezza: taglio, colore, stile","Your salon in Porlezza: cut, colour, style",
 "Raimondo Hair Diffusion è il salone di Porlezza per chi cerca un taglio curato e un colore fatto bene. Questo mini-sito mostra servizi e lavori e permette di prenotare in pochi secondi.",
 [("Taglio","Tagli donna e uomo, consulenza prima di iniziare."),("Colore","Colore, schiariture e trattamenti per capelli sani."),("Styling","Piega e acconciature per ogni occasione."),("Prenota","Chiama o scrivi: fissiamo insieme il tuo appuntamento.")],
 [("Porlezza","in Via Ceresio"),("Listino","chiaro e online"),("Prenota","in pochi secondi")],"Prenota un appuntamento"),
("bar-trattoria-la-cusinese","Bar Trattoria La Cusinese","Trattoria · Pizzeria","Cusino · Val Cavargna","Piazza S. Giovanni 3, 22010 Cusino (CO)","+39 0344 66411","39034466411",None,("#6B3E26","#D9B166"),"zuppa","ristorante","nuovo",0,
 "Dal 1987, i sapori veri della Val Cavargna","Since 1987, the true flavours of Val Cavargna",
 "Dal 1987 La Cusinese porta in tavola la cucina della valle: menu tipici su prenotazione e il tradizionale menu del venerdì. Un punto di sosta per escursionisti, gruppi e chi ama le cose genuine.",
 [("Menu tipici","Piatti della tradizione su prenotazione, per gruppi e famiglie."),("Menu del venerdì","L'appuntamento settimanale con la cucina di valle."),("Pizza","La pizza della casa, anche da asporto."),("Escursionisti","Sosta ideale tra i sentieri della Val Cavargna.")],
 [("1987","anno di nascita"),("Val Cavargna","sapori di valle"),("Gruppi","menu su prenotazione")],"Prenota un tavolo"),
("campeggio-san-rocco","Campeggio San Rocco","Campeggio","Valsolda · Dasio","Via Leonardo da Vinci 10, 22010 Valsolda (CO)","+39 0344 68500","39034468500","campeggiosanrocco@yahoo.com",("#1E6B52","#E8C872"),"campeggio","lago_montagne","rifacimento",0,
 "Vacanze in tenda e camper sul lago di Lugano","Tent and camper holidays on Lake Lugano",
 "A Dasio, in Valsolda, il Campeggio San Rocco accoglie tende e camper a due passi dal lago di Lugano. La nuova versione del sito mostra piazzole, servizi e prezzi in modo chiaro, con richiesta di disponibilità diretta.",
 [("Piazzole","Spazi per tende, camper e roulotte immersi nel verde."),("Servizi","Bagni, docce e servizi essenziali per un soggiorno sereno."),("Lago e dintorni","Bagno nel lago, passeggiate e borghi della Valsolda."),("Disponibilità","Richiedi le date: rispondiamo noi, senza portali.")],
 [("Lago di Lugano","a due passi"),("Piazzole","tende e camper"),("Diretto","niente commissioni")],"Richiedi disponibilità"),
("sied-srl","Sied S.r.l.","Elettricista · Domotica","Porlezza · Carlazzo","Via delle Noci 29, 22018 Porlezza (CO)","0344 71122","39034471122","info@siedsrl.net",("#0B3C5D","#F2B705"),"elettricista","elettricista","rifacimento",0,
 "Impianti elettrici e domotica tra Porlezza e Menaggio","Electrical systems and home automation between Porlezza and Menaggio",
 "Sied S.r.l. realizza e manutiene impianti elettrici civili e industriali, con soluzioni di domotica per case e attività della zona. Il nuovo sito presenta servizi e zona servita in modo professionale, con richiesta di preventivo online.",
 [("Impianti elettrici","Nuovi impianti e adeguamenti a norma, civili e industriali."),("Domotica","Controllo luci, clima e sicurezza dal telefono."),("Manutenzione","Assistenza e verifiche periodiche per privati e aziende."),("Preventivo","Raccontaci il lavoro: ti richiamiamo con una proposta chiara.")],
 [("Zona","Porlezza–Menaggio"),("Preventivi","online e rapidi"),("A norma","impianti certificati")],"Richiedi un preventivo"),
("trattoria-della-vigna","Trattoria della Vigna","Ristorante lombardo","Porlezza · Begna","Via Al Portico 3, 22018 Porlezza (CO)","0344 61184","39034461184",None,("#5C374C","#D9B166"),"vino","pasta","nuovo",4,
 "Cucina lombarda di tradizione a Begna","Traditional Lombard cuisine in Begna",
 "A Begna, frazione di Porlezza, la Trattoria della Vigna è un'istituzione: cucina lombarda, ambiente familiare e centinaia di recensioni positive. Questo sito porta menu, orari e prenotazioni finalmente online.",
 [("Cucina lombarda","I piatti della tradizione, preparati come una volta."),("Menu stagionale","Proposte che cambiano con le stagioni e il mercato."),("Vini","Una selezione per accompagnare ogni piatto."),("Prenota","Un tocco per chiamare: il tavolo è tuo.")],
 [("900+","valutazioni Google"),("Begna","frazione di Porlezza"),("Tradizione","cucina lombarda")],"Prenota un tavolo"),
("il-crotto-del-lago","Il Crotto del Lago","Ristorante di pesce","Porlezza · Cima","Via Fontanella 3, 22018 Porlezza (CO)","0344 69132","39034469132","ilcrottodellago@hotmail.it",("#0F4C5C","#E0A458"),"pesce","terrazza","nuovo",3,
 "Pesce di lago e cucina italiana a Cima","Lake fish and Italian cuisine in Cima",
 "A Cima, sul lago di Lugano, Il Crotto del Lago è celebre per il pesce di lago e l'accoglienza familiare: quasi mille recensioni lo raccontano. Il sito porta menu e prenotazioni dirette, in collegamento con Alimentari Manzolini, della stessa gestione.",
 [("Pesce di lago","Le specialità del Ceresio, fresche e di stagione."),("Cucina italiana","Classici e proposte del giorno per tutti i gusti."),("Terrazza sul lago","Pranzo e cena con vista sull'acqua."),("Prenota diretto","Chiama o scrivi: niente intermediari.")],
 [("950+","valutazioni Google"),("Cima","sul lago di Lugano"),("Dal 1930","con Manzolini")],"Prenota un tavolo"),
("agriturismo-patch-of-heaven","Agriturismo Patch of Heaven","Agriturismo","Claino con Osteno","Via Tremesco, 22010 Claino con Osteno (CO)","339 544 6183","393395446183",None,("#4A6741","#E8C872"),"agriturismo","lago_montagne","nuovo",0,
 "Un angolo di paradiso tra lago e montagna","A patch of heaven between lake and mountains",
 "Patch of Heaven è un agriturismo speciale sopra Claino con Osteno: cucina lombarda ed emiliana, prodotti a km 0 e una vista che ripaga il viaggio, anche a piedi. Il sito racconta l'esperienza e rende la prenotazione semplice.",
 [("Cucina km 0","Menu lombardo ed emiliano con prodotti dell'azienda."),("Come arrivare","Indicazioni chiare in auto e a piedi, con mappa."),("Vista lago","Un panorama unico sul lago di Lugano e le valli."),("Prenota","Prenotazione obbligatoria: scrivici su WhatsApp.")],
 [("Km 0","prodotti propri"),("Vista lago","panorama unico"),("Anche a piedi","sentieri e natura")],"Prenota il tuo tavolo"),
("ristoro-del-pellegrino","Ristoro del Pellegrino","Ristorante","Valsolda · Cressogno","Via al Santuario 41/43, 22010 Valsolda (CO)","0344 69022","39034469022",None,("#37505C","#D9B166"),"terrazza","lago_paese","nuovo",0,
 "Terrazza vista lago tra Santuario e Villa Fogazzaro","Lake-view terrace between the Sanctuary and Villa Fogazzaro",
 "A Cressogno, il Ristoro del Pellegrino accoglie viaggiatori e pellegrini con una terrazza affacciata sul lago di Lugano, a pochi passi dal Santuario della Caravina e da Villa Fogazzaro. Il sito multilingue guida ospiti italiani e stranieri a menu e prenotazioni.",
 [("Terrazza vista lago","Pranzo e cena guardando l'acqua e le montagne."),("Cucina del territorio","Piatti locali e proposte stagionali."),("Nei dintorni","Santuario della Caravina e Villa Fogazzaro a pochi minuti."),("Gruppi e tour","Accogliamo gruppi e visitatori: prenota in anticipo.")],
 [("Vista lago","terrazza panoramica"),("IT · EN · DE","ospiti internazionali"),("Valsolda","cuore del Ceresio")],"Prenota un tavolo"),
("alimentari-manzolini","Alimentari Manzolini","Alimentari · Enoteca · Prodotti tipici","Porlezza","Via Giuseppe Garibaldi 27, 22018 Porlezza (CO)","0344 61158","39034461158",None,("#7A3B2E","#E8C872"),"formaggi","vino","nuovo",3,
 "Dal 1930, i sapori veri di Porlezza","Since 1930, the true flavours of Porlezza",
 "Dal 1930 Alimentari Manzolini porta in tavola i prodotti tipici del territorio: salumi, formaggi, vini e specialità locali nel centro di Porlezza. La vetrina online mostra il meglio del negozio e permette di ordinare per il ritiro.",
 [("Prodotti tipici","Salumi, formaggi e specialità delle valli e del lago."),("Enoteca","Vini locali e nazionali per ogni occasione."),("Cesti regalo","Confezioni su misura per feste e ricorrenze."),("Ordina e ritira","Scrivi o chiama: prepariamo noi la tua spesa.")],
 [("1930","anno di nascita"),("Centro","di Porlezza"),("Tipici","prodotti del territorio")],"Ordina per il ritiro"),
("pizzeria-lugano","Pizzeria Lugano","Pizzeria · Ristorante","Menaggio","Via Como 26, 22017 Menaggio (CO)","+39 0344 31664","39034431664",None,("#8C2F1B","#E8C872"),"pizza","ristorante","nuovo",5,
 "Pizza e cucina nel centro di Menaggio","Pizza and kitchen in the centre of Menaggio",
 "Nel centro di Menaggio, la Pizzeria Lugano è una tappa fissa per residenti e turisti del lago di Como. Con questo sito il menu si legge in tre lingue e il tavolo si prenota in un tocco, anche dall'estero.",
 [("Pizza","Le nostre pizze, classiche e speciali, con menu online."),("Cucina","Piatti italiani per pranzo e cena."),("Asporto","Pizza da portare via: ordina e ritira."),("Prenota","Chiama o scrivi su WhatsApp: rispondiamo noi.")],
 [("Centro","di Menaggio"),("IT · EN · DE","menu multilingue"),("Lago di Como","a due passi")],"Prenota un tavolo"),
("ristorante-la-baita","Ristorante La Baita","Ristorante tipico","Menaggio · Paullo","Via A. Wyatt 60, 22017 Menaggio (CO)","+39 338 7298487","393387298487",None,("#5B4A2F","#D9B166"),"zuppa","lago_montagne","nuovo",0,
 "Polenta uncia e brasato sopra Menaggio","Polenta uncia and braised beef above Menaggio",
 "A Paullo, sulle colline di Menaggio, La Baita serve la cucina lombarda più autentica: polenta uncia, brasato e sapori di montagna, con la calma di un posto fuori dal traffico. Il sito spiega come arrivare e rende la prenotazione immediata.",
 [("Cucina lombarda","Polenta uncia, brasato e piatti della tradizione."),("Come arrivare","Indicazioni e parcheggio: salire è facile."),("Eventi","Pranzi di famiglia e ricorrenze in collina."),("Prenota","Chiama o scrivi: ti aspettiamo a Paullo.")],
 [("Paullo","colline di Menaggio"),("Tipico","cucina lombarda"),("Tranquillità","fuori dal traffico")],"Prenota un tavolo"),
("la-trattoria-costantin","La Trattoria Costantin","Trattoria · Pizzeria","Menaggio","Via Carlo Camozzi 16, 22017 Menaggio (CO)","+39 0344 32617","39034432617",None,("#6E2B2B","#C9A227"),"pasta","pizza","rifacimento",0,
 "Trattoria storica nel cuore di Menaggio","Historic trattoria in the heart of Menaggio",
 "La Trattoria Costantin è un nome storico del centro di Menaggio: cucina italiana e pizza in un ambiente accogliente. Il nuovo sito su dominio proprio sostituisce la pagina gratuita con menu aggiornabile e prenotazione tavolo online.",
 [("Cucina italiana","Classici di trattoria e proposte stagionali."),("Pizza","Pizza per tutti i gusti, anche da asporto."),("Menu online","Sempre aggiornato, leggibile dal telefono."),("Prenota","Riserva il tavolo in pochi secondi.")],
 [("Storica","trattoria di Menaggio"),("Dominio proprio","niente pagine gratuite"),("Menu","aggiornabile online")],"Prenota un tavolo"),
("hotel-riviera","Hotel Riviera","Hotel 3 stelle · Ristorante","Griante · Cadenabbia","Via Statale Regina 43, 22011 Griante (CO)","+39 0344 40422","39034440422","info@hriviera.com",("#0E3A53","#C9A227"),"hotel","terrazza","rifacimento",6,
 "Fronte lago a Cadenabbia, prenota diretto e risparmia","Lakefront in Cadenabbia, book direct and save",
 "L'Hotel Riviera accoglie gli ospiti fronte lago a Cadenabbia, con ristorante e la comodità del traghetto vicino. Il nuovo sito unico sostituisce i due siti datati: prenotazione diretta senza commissioni, offerte per chi prenota qui e contenuti in più lingue.",
 [("Camere fronte lago","Camere comode, molte con vista sul lago di Como."),("Ristorante","Cucina italiana e menu stagionale in hotel."),("Prenota diretto","Miglior prezzo garantito prenotando da questo sito."),("Escursioni","Villa Carlotta, Bellagio e traghetti a portata di mano.")],
 [("Fronte lago","a Cadenabbia"),("600+","recensioni"),("Diretto","zero commissioni")],"Prenota il soggiorno"),
("bb-a-casa-di-anna","B&B A Casa di Anna","Bed & Breakfast","Menaggio","Via Luigi Cadorna 9, 22017 Menaggio (CO)","+39 328 0534643","393280534643","anna.dellorto@hotmail.it",("#7D5BA6","#F2D8CF"),"camera_bb","lago_paese","rifacimento",10,
 "Accoglienza di casa nel centro di Menaggio","Homely welcome in the centre of Menaggio",
 "A Casa di Anna è il B&B centrale di Menaggio dove sentirsi a casa: camere curate, colazione e consigli di chi il lago lo vive ogni giorno. Il nuovo sito su dominio proprio rende la prenotazione diretta semplice, in italiano e inglese.",
 [("Camere","Camere accoglienti e silenziose, nel centro di Menaggio."),("Colazione","Colazione con prodotti freschi e locali."),("Prenota diretto","Richiedi le date: rispondiamo noi, senza portali."),("Il lago","Traghetti, spiagge e passeggiate a pochi minuti.")],
 [("4,9","valutazione ospiti"),("Centro","di Menaggio"),("Diretto","prenota senza portali")],"Richiedi disponibilità"),
("lido-di-lenno","Lido di Lenno","Beach club · Ristorante","Tremezzina · Lenno","Via Comoedia 19, 22016 Tremezzina (CO)","+39 0344 57093","39034457093","info@lidodilenno.com",("#0E7C86","#F4D35E"),"spiaggia","lago_montagne","rifacimento",8,
 "Il tuo posto al sole sul Golfo di Venere","Your place in the sun on the Gulf of Venus",
 "Il Lido di Lenno è il beach club sul Golfo di Venere: lettini, bagno nel lago e ristorante con vista. La nuova versione del sito aggiorna orari e stagione e permette di prenotare lettini e tavoli online, in più lingue.",
 [("Beach club","Lettini e ombrelloni prenotabili online."),("Ristorante","Pranzo e aperitivo vista lago."),("Eventi","Serate ed eventi privati sul Golfo di Venere."),("Stagione","Orari e aperture sempre aggiornati.")],
 [("Golfo di Venere","uno dei più belli del lago"),("Online","prenota lettini e tavoli"),("Stagione","orari aggiornati")],"Prenota lettini o tavolo"),
("nautic-planet","Nautic Planet","Noleggio barche · Taxi boat","Menaggio · Tremezzo","Viale Benedetto Castelli 9, 22017 Menaggio (CO)","+39 327 1338417","393271338417","nauticplanet@gmail.com",("#073B4C","#06D6A0"),"barca","lago_paese","rifacimento",7,
 "Il lago di Como dalla tua barca, dal 2008","Lake Como from your boat, since 2008",
 "Dal 2008 Nautic Planet noleggia barche e offre taxi boat tra Menaggio e Tremezzo: la libertà di scoprire ville e borghi dall'acqua. Il nuovo sito mostra barche e prezzi in chiaro, con prenotazione online e acconto.",
 [("Noleggio barche","Barche per ogni esigenza, anche senza patente dove consentito."),("Taxi boat","Trasferimenti e tour privati sul lago."),("Prezzi chiari","Listino trasparente, niente sorprese."),("Prenota online","Scegli barca e orario, conferma con acconto.")],
 [("2008","anno di nascita"),("2 basi","Menaggio e Tremezzo"),("Online","prenota con acconto")],"Prenota la tua barca"),
("giemme","Giemme","Boutique abbigliamento","Menaggio","Via al Lago 1, 22017 Menaggio (CO)","+39 0344 32925","39034432925","nicolettacereghini@gmail.com",("#3D348B","#E8C872"),"boutique","boutique","nuovo",0,
 "Moda multimarca nel centro storico di Menaggio","Multi-brand fashion in Menaggio's historic centre",
 "Giemme è la boutique multimarca di Via al Lago, nel centro storico di Menaggio: collezioni selezionate e consulenza personale. La vetrina online mostra le nuove collezioni e permette di prenotare i capi in negozio.",
 [("Collezioni","Selezione multimarca donna e uomo, ogni stagione."),("Novità","Gli arrivi della stagione, anche su Instagram."),("Prenota in negozio","Metti da parte il tuo capo: passa a provarlo."),("Consulenza","Aiuto nella scelta, con la calma di una boutique vera.")],
 [("Centro storico","di Menaggio"),("Multimarca","selezione curata"),("In negozio","prova e ritira")],"Prenota in negozio"),
]

CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;color:#222;background:#fff;line-height:1.6}
h1,h2,h3{font-family:Georgia,'Times New Roman',serif;line-height:1.15;margin:0 0 .5rem}
a{color:inherit}.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
.ribbon{background:#111;color:#fff;font-size:.82rem;text-align:center;padding:.45rem 1rem}
.ribbon b{color:#ffd76a}
header{position:sticky;top:0;background:rgba(255,255,255,.96);backdrop-filter:blur(6px);border-bottom:1px solid #eee;z-index:50}
.nav{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:.7rem 0}
.logo{font-family:Georgia,serif;font-weight:700;font-size:1.15rem;color:var(--p);text-decoration:none}
.links{display:flex;gap:1.1rem;align-items:center;font-size:.95rem}
.links a{text-decoration:none;color:#444}.links a:hover{color:var(--p)}
.lang{display:flex;gap:.25rem}.lang button{border:1px solid #ddd;background:#fff;border-radius:999px;padding:.15rem .6rem;cursor:pointer;font-size:.8rem}
.lang button.on{background:var(--p);color:#fff;border-color:var(--p)}
.btn{display:inline-block;background:var(--p);color:#fff!important;text-decoration:none;padding:.7rem 1.3rem;border-radius:999px;font-weight:600;border:2px solid var(--p)}
.btn.alt{background:transparent;color:var(--p)!important}
.btn.light{background:#fff;color:var(--p)!important;border-color:#fff}
.hero{position:relative;color:#fff;background:#000}
.hero img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.62}
.hero .in{position:relative;padding:5.2rem 0 4.2rem;max-width:720px}
.hero .zone{text-transform:uppercase;letter-spacing:.14em;font-size:.8rem;color:#ffe9a8;font-weight:700}
.hero h1{font-size:clamp(2.1rem,6vw,3.4rem);margin:.4rem 0 .6rem}
.hero p{font-size:1.12rem;max-width:560px}
.cta{display:flex;gap:.7rem;flex-wrap:wrap;margin-top:1.3rem}
.badges{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:1.2rem}
.badges span{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.35);padding:.25rem .7rem;border-radius:999px;font-size:.83rem}
section{padding:3.4rem 0}section.alt{background:var(--bg)}
.kicker{color:var(--p);font-weight:700;text-transform:uppercase;letter-spacing:.12em;font-size:.78rem}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:2.2rem;align-items:center}
.grid2 img{width:100%;height:100%;max-height:420px;object-fit:cover;border-radius:18px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem;margin-top:1.4rem}
.card{background:#fff;border:1px solid #eee;border-top:4px solid var(--a);border-radius:14px;padding:1.2rem;box-shadow:0 4px 18px rgba(0,0,0,.05)}
.card h3{color:var(--p);font-size:1.08rem}.card p{margin:0;color:#555;font-size:.95rem}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:1rem;margin-top:1.4rem}
.stat{background:var(--p);color:#fff;border-radius:14px;padding:1.3rem;text-align:center}
.stat b{display:block;font-family:Georgia,serif;font-size:1.7rem;color:#ffe9a8}.stat span{font-size:.9rem;opacity:.92}
.contact{background:#fff;border:1px solid #eee;border-radius:18px;padding:1.6rem;box-shadow:0 6px 24px rgba(0,0,0,.06)}
.contact p{margin:.35rem 0}.contact .big{font-size:1.25rem;font-weight:700;color:var(--p)}
.note{font-size:.86rem;color:#777}
footer{background:#151515;color:#ddd;padding:2.2rem 0 5.5rem;font-size:.92rem}
footer .demo{color:#aaa;font-size:.82rem;margin-top:1rem;border-top:1px solid #333;padding-top:1rem}
.mobilebar{display:none}
@media(max-width:760px){.links a{display:none}.grid2{grid-template-columns:1fr}.hero .in{padding:3.4rem 0 3rem}
.mobilebar{display:grid;grid-template-columns:1fr 1fr;position:fixed;bottom:0;left:0;right:0;z-index:60;box-shadow:0 -2px 14px rgba(0,0,0,.18)}
.mobilebar a{text-align:center;padding:.95rem .5rem;text-decoration:none;font-weight:700;color:#fff;background:var(--p)}
.mobilebar a:last-child{background:var(--a);color:#1a1a1a}}
"""

JS = """
const langBtns=document.querySelectorAll('.lang button');
function setLang(l){document.querySelectorAll('.i18n').forEach(el=>{if(!el.dataset.it)el.dataset.it=el.textContent;el.textContent=(l==='en'&&el.dataset.en)?el.dataset.en:el.dataset.it;});langBtns.forEach(b=>b.classList.toggle('on',b.dataset.lang===l));document.documentElement.lang=l;}
langBtns.forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.lang)));
"""

def wa_link(digits, name):
    if digits.startswith("39") and len(digits) > 4 and digits[2] == "3":
        txt = urllib.parse.quote(f"Buongiorno, vorrei informazioni da {name}.")
        return f"https://wa.me/{digits}?text={txt}"
    return None

def site_html(s):
    (slug,name,cat,zone,addr,phone,disp_email,phone_digits,email,palette,hero,about_img,tipo,top10,tag_it,tag_en,about,services,highlights,cta) = (s[0],s[1],s[2],s[3],s[4],s[5],s[5],s[6],s[7],s[8],s[9],s[10],s[11],s[12],s[13],s[14],s[15],s[16],s[17],s[18])
    p,a = palette
    wa = wa_link(phone_digits, name)
    maps = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{name} {addr}")
    second_cta = (f'<a class="btn alt" href="{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa else f'<a class="btn alt" href="{maps}" target="_blank" rel="noopener"><span class="i18n" data-en="Directions">Indicazioni</span></a>')
    email_line = f'<p>✉️ <a href="mailto:{email}">{email}</a></p>' if email else ""
    change_title = "Un sito nuovo, finalmente online" if tipo=="nuovo" else "La nuova versione del sito"
    change_title_en = "A brand-new website, finally online" if tipo=="nuovo" else "The new version of the website"
    change_txt = ("Fino a oggi chi cercava questa attività online trovava solo social e portali. Questo sito mette menu/servizi, orari e prenotazioni in un unico posto, leggibile dal telefono e pronto per i turisti stranieri."
      if tipo=="nuovo" else
      "Questa versione sostituisce il sito precedente: grafica moderna e veloce sul telefono, contenuti aggiornabili, prenotazione diretta senza commissioni dei portali e versioni per gli ospiti stranieri.")
    change_txt_en = ("Until now, people searching online found only social media and portals. This website puts menu/services, opening hours and bookings in one place, readable on phones and ready for foreign guests."
      if tipo=="nuovo" else
      "This version replaces the previous website: modern, fast on phones, easy to update, direct booking with no portal commissions, and versions for foreign guests.")
    cards = "\n".join(f'<div class="card"><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></div>' for t,d in services)
    stats = "\n".join(f'<div class="stat"><b>{html.escape(b)}</b><span>{html.escape(small)}</span></div>' for b,small in highlights)
    ld = {"@context":"https://schema.org","@type":"LocalBusiness","name":name,"description":tag_it,"telephone":phone,"address":addr}
    if email: ld["email"] = email
    mobile_second = (f'<a href="{wa}" target="_blank" rel="noopener">WhatsApp</a>' if wa else f'<a href="{maps}" target="_blank" rel="noopener">Indicazioni</a>')
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(name)} — {html.escape(cat)} a {html.escape(zone)}</title>
<meta name="description" content="{html.escape(tag_it)}. {html.escape(addr)}. Telefono {html.escape(phone)}.">
<meta property="og:title" content="{html.escape(name)} — {html.escape(zone)}">
<meta property="og:description" content="{html.escape(tag_it)}">
<meta property="og:image" content="{img(hero,1200)}">
<meta property="og:type" content="website">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>:root{{--p:{p};--a:{a};--bg:#FAF7F2}}{CSS}</style>
</head>
<body>
<div class="ribbon">✨ <b>Anteprima gratuita</b> preparata da Mattia per {html.escape(name)} — contenuti e foto da confermare con il titolare</div>
<header><div class="wrap nav">
<a class="logo" href="#top">{html.escape(name)}</a>
<nav class="links">
<a href="#chi-siamo" class="i18n" data-en="About">Chi siamo</a>
<a href="#servizi" class="i18n" data-en="Services">Servizi</a>
<a href="#perche-noi" class="i18n" data-en="Why us">Perché noi</a>
<a href="#contatti" class="i18n" data-en="Contact">Contatti</a>
<span class="lang"><button data-lang="it" class="on">IT</button><button data-lang="en">EN</button></span>
<a class="btn" href="tel:+{phone_digits}">📞 <span class="i18n" data-en="Call">Chiama</span></a>
</nav></div></header>

<div class="hero" id="top"><img class="bg" src="{img(hero)}" alt="{html.escape(name)} — {html.escape(zone)}">
<div class="wrap in">
<div class="zone">{html.escape(cat)} · {html.escape(zone)}</div>
<h1>{html.escape(name)}</h1>
<p class="i18n" data-en="{html.escape(tag_en)}">{html.escape(tag_it)}</p>
<div class="cta"><a class="btn light" href="tel:+{phone_digits}">{html.escape(cta)}</a>{second_cta.replace('btn alt','btn light')}</div>
<div class="badges"><span class="i18n" data-en="Direct booking, no middlemen">Prenotazione diretta, senza intermediari</span><span class="i18n" data-en="Info always up to date">Informazioni sempre aggiornate</span><span>IT · EN</span></div>
</div></div>

<section id="chi-siamo"><div class="wrap grid2">
<div><div class="kicker i18n" data-en="About us">Chi siamo</div>
<h2 class="i18n" data-en="Welcome to {html.escape(name)}">Benvenuti da {html.escape(name)}</h2>
<p>{html.escape(about)}</p>
<p class="note i18n" data-en="Demo text: final copy will be written together with the owner.">Testo dimostrativo: i contenuti definitivi saranno scritti insieme al titolare.</p></div>
<img src="{img(about_img,1000)}" alt="{html.escape(name)}">
</div></section>

<section class="alt" id="servizi"><div class="wrap">
<div class="kicker i18n" data-en="What we offer">Cosa offriamo</div>
<h2 class="i18n" data-en="Our services">I nostri servizi</h2>
<div class="cards">{cards}</div>
</div></section>

<section id="perche-noi"><div class="wrap">
<div class="kicker i18n" data-en="Why choose us">Perché sceglierci</div>
<h2 class="i18n" data-en="{html.escape(change_title_en)}">{html.escape(change_title)}</h2>
<p class="i18n" data-en="{html.escape(change_txt_en)}">{html.escape(change_txt)}</p>
<div class="stats">{stats}</div>
</div></section>

<section class="alt" id="contatti"><div class="wrap">
<div class="kicker i18n" data-en="Contact">Contatti</div>
<h2 class="i18n" data-en="Get in touch">Contattaci</h2>
<div class="contact">
<p class="big">{html.escape(name)}</p>
<p>📍 {html.escape(addr)}</p>
<p>📞 <a href="tel:+{phone_digits}">{html.escape(phone)}</a></p>
{email_line}
<p class="note i18n" data-en="Opening hours: to be confirmed with the owner.">Orari di apertura: da confermare con il titolare.</p>
<div class="cta"><a class="btn" href="tel:+{phone_digits}">{html.escape(cta)}</a>{second_cta}<a class="btn alt" href="{maps}" target="_blank" rel="noopener"><span class="i18n" data-en="Open in Google Maps">Apri in Google Maps</span></a></div>
</div></div></section>

<footer><div class="wrap">
<b>{html.escape(name)}</b> · {html.escape(addr)} · {html.escape(phone)}
<div class="demo">Anteprima dimostrativa preparata da Mattia (San Nazzaro Val Cavargna) per presentare il progetto del sito. Foto di repertorio (Unsplash) da sostituire con le foto reali dell'attività; testi, orari e servizi da confermare con il titolare prima della pubblicazione.</div>
</div></footer>
<div class="mobilebar"><a href="tel:+{phone_digits}">📞 Chiama</a>{mobile_second}</div>
<script>{JS}</script>
</body>
</html>
"""

# ---------- hub index ----------
def hub_html():
    cards = []
    for s in S:
        slug,name,cat,zone = s[0],s[1],s[2],s[3]
        tipo = "Sito nuovo" if s[11]=="nuovo" else "Rifacimento"
        top = f'<span class="top">Top {s[12]}</span>' if s[12] else ""
        cards.append(f'''<a class="card" href="siti/{slug}/">
<img src="{img(s[9],800)}" alt="{html.escape(name)}">
<div class="b"><span class="badge">{tipo}</span>{top}<h3>{html.escape(name)}</h3><p>{html.escape(cat)} · {html.escape(zone)}</p><p class="tag">{html.escape(s[13])}</p></div></a>''')
    return f"""<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Siti pronti — aziende di Porlezza, Menaggio e dintorni</title>
<meta name="description" content="Anteprime di siti web personalizzati per 21 attività prioritarie tra Porlezza, Menaggio, Valsolda e Lago di Como.">
<style>
body{{margin:0;font-family:-apple-system,'Segoe UI',Roboto,Arial,sans-serif;background:#0F2233;color:#fff}}
.wrap{{max-width:1140px;margin:0 auto;padding:0 20px}}
.hero{{padding:3.4rem 0 1.6rem}}.hero h1{{font-family:Georgia,serif;font-size:clamp(1.9rem,5vw,3rem);margin:.3rem 0}}
.hero p{{color:#cfe0ec;max-width:720px}}.kicker{{color:#ffd76a;text-transform:uppercase;letter-spacing:.14em;font-size:.78rem;font-weight:700}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:1.1rem;padding:1.4rem 0 3rem}}
.card{{background:#fff;color:#222;border-radius:16px;overflow:hidden;text-decoration:none;box-shadow:0 8px 24px rgba(0,0,0,.25)}}
.card img{{width:100%;height:170px;object-fit:cover;display:block}}
.b{{padding:1rem 1.1rem 1.2rem}}.b h3{{margin:.4rem 0 .2rem;font-family:Georgia,serif;color:#0F4C5C}}
.b p{{margin:.15rem 0;color:#555;font-size:.92rem}}.tag{{color:#333!important}}
.badge{{background:#0F4C5C;color:#fff;font-size:.72rem;font-weight:700;padding:.2rem .55rem;border-radius:999px;text-transform:uppercase;letter-spacing:.05em}}
.top{{background:#C9A227;color:#1a1a1a;font-size:.72rem;font-weight:800;padding:.2rem .55rem;border-radius:999px;margin-left:.35rem}}
.data{{background:#14334d;border-radius:16px;padding:1.4rem;margin-bottom:3rem}}
.data a{{color:#ffd76a}}footer{{color:#9db4c6;font-size:.85rem;padding-bottom:2.5rem}}
</style></head><body>
<div class="wrap hero"><div class="kicker">Porlezza · Menaggio · Valsolda · Lago di Como</div>
<h1>Siti pronti per le aziende della zona</h1>
<p>21 anteprime personalizzate per le attività con priorità Alta: chi non ha ancora un sito e chi ce l'ha da rifare. Ogni anteprima è pronta da mostrare al titolare sul telefono: contenuti dimostrativi da confermare, contatti reali, foto di repertorio da sostituire con quelle dell'attività.</p></div>
<div class="wrap"><div class="grid">{''.join(cards)}</div>
<div class="data"><h2>Dati completi</h2>
<p>L'elenco completo delle 42 attività (contatti, sito attuale, problema trovato, proposta e prossimo passo) è in <a href="dati/aziende.csv">dati/aziende.csv</a> e <a href="dati/aziende.json">dati/aziende.json</a>. Le istruzioni sono nel <a href="README.md">README</a>.</p></div>
<footer>Anteprime preparate da Mattia — San Nazzaro Val Cavargna. Foto: Unsplash (licenza libera), da sostituire con le foto reali di ogni attività prima della pubblicazione.</footer></div>
</body></html>
"""

def load_excel_rows():
    path = os.path.expanduser("~/workspace/clienti-siti-web-porlezza-menaggio/build_excel.py")
    tree = ast.parse(open(path, encoding="utf-8").read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and node.targets[0].id == "R":
            return ast.literal_eval(node.value)
    raise SystemExit("R non trovato")

def main():
    os.makedirs(os.path.join(OUT, "dati"), exist_ok=True)
    # siti
    for s in S:
        d = os.path.join(OUT, "siti", s[0]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(site_html(s))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(hub_html())
    # dati
    rows = load_excel_rows()
    cols = ["priorita","nome","categoria","zona","indirizzo","telefono","email","sito_attuale","tipo_opportunita","problema_trovato","cosa_proporre","prossimo_passo","fonte"]
    buf = io.StringIO(); w = csv.writer(buf); w.writerow(cols)
    for r in rows: w.writerow(list(r))
    open(os.path.join(OUT,"dati","aziende.csv"),"w",encoding="utf-8",newline="").write(buf.getvalue())
    data = [dict(zip(cols, r)) for r in rows]
    open(os.path.join(OUT,"dati","aziende.json"),"w",encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2))
    # README
    lines = ["# Siti dintorni — Porlezza, Menaggio e dintorni","",
    "Anteprime di siti web personalizzati per le attività locali da contattare, preparate da Mattia (San Nazzaro Val Cavargna).",
    "","## Cosa c'è in questa repo","",
    "- `index.html` — pagina indice con tutte le anteprime (apribile anche con GitHub Pages).",
    "- `siti/<nome-azienda>/index.html` — 21 siti dimostrativi personalizzati per le aziende con **priorità Alta**: chi non ha un sito proprio e chi ce l'ha da rifare. Ogni sito ha contatti reali, pulsante chiama/WhatsApp, mappa, versione inglese dei testi principali e grafica ottimizzata per telefono.",
    "- `dati/aziende.csv` e `dati/aziende.json` — elenco completo delle **42 attività** (21 Alta, 19 Media, 2 Bassa) con contatti pubblici, sito attuale, problema trovato, proposta e prossimo passo. Sono gli stessi dati del file Excel consegnato a parte (l'Excel non è in repo perché il caricamento accetta solo file di testo).",
    "","## I 21 siti pronti (priorità Alta)","",
    "| # | Azienda | Zona | Tipo | Anteprima |","|---|---|---|---|---|"]
    for i,s in enumerate(S,1):
        tipo = "Sito nuovo" if s[11]=="nuovo" else "Rifacimento"
        top = f" · Top {s[12]}" if s[12] else ""
        lines.append(f"| {i} | {s[1]} | {s[3]} | {tipo}{top} | [Apri](siti/{s[0]}/index.html) |")
    lines += ["","## Come mostrare le anteprime","",
    "1. Apri `index.html` dal telefono (o attiva GitHub Pages su questa repo: Settings → Pages → branch `main`, cartella root) e scegli l'azienda.",
    "2. Mostra al titolare la sua anteprima: nome, foto, servizi e pulsanti di contatto sono già personalizzati.",
    "3. Spiega che foto e testi sono dimostrativi: quelli definitivi si fanno con le foto reali dell'attività e i contenuti confermati dal titolare (menu, orari, servizi).",
    "4. Segna l'esito del contatto nel file Excel (colonne Stato contatto / Data / Esito).",
    "","## Note oneste","",
    "- Le foto sono di repertorio Unsplash (licenza libera) e vanno sostituite con le foto reali di ogni attività prima di pubblicare il suo sito.",
    "- Telefoni, indirizzi ed email sono quelli pubblici trovati nelle schede attività il 18/12/2026. Le email segnate «da verificare» nei dati non erano in fonti pubbliche: vanno chieste al titolare.",
    "- Orari, menu e servizi nelle anteprime sono dimostrativi e vanno confermati con ogni titolare.",
    "- Le anteprime portano una striscia «Anteprima gratuita»: va rimossa quando il sito diventa quello ufficiale dell'azienda.",
    "","## Prossimi passi","",
    "- [ ] Attivare GitHub Pages per avere un link pubblico da mandare ai titolari.",
    "- [ ] Preparare le anteprime anche per le aziende priorità Media, man mano che servono.",
    "- [ ] Per ogni cliente acquisito: dominio intestato a lui, foto reali, contenuti definitivi, scheda Google curata.",
    ""]
    open(os.path.join(OUT,"README.md"),"w",encoding="utf-8").write("\n".join(lines))
    print("OK siti:", len(S), "aziende dati:", len(rows))

if __name__ == "__main__":
    main()
