# Siti dintorni — Porlezza, Menaggio e dintorni

Anteprime di siti web personalizzati per le attività locali da contattare, preparate da Mattia (San Nazzaro Val Cavargna).

## Cosa c'è in questa repo

- `index.html` — pagina indice con tutte le anteprime e filtri per zona e categoria. Link pubblico: https://1mattia.github.io/siti-dintorni/
- `siti/<nome-azienda>/index.html` — 21 siti dimostrativi personalizzati per le aziende con **priorità Alta** (v3, 18/12/2026): **una grafica diversa per ogni azienda** (osteria con tovaglia a quadretti, barber scuro con striscia da barbiere, poster vintage 1987, lavagna con gessetti, hotel déco, B&B con polaroid, mercato con tendina e cartellini, biglietti nautici, boutique editoriale, blueprint tecnico…), colori naturali senza neon, layout e contenuti pensati per la categoria (menu e prenotazione tavolo, barra di prenotazione e camere, servizi e appuntamenti, vetrina e ordine per il ritiro, preventivo, flotta e itinerari), moduli che aprono la richiesta già compilata su WhatsApp o email, galleria con ingrandimento, FAQ, mappa integrata e versione inglese. **Responsive verificato** con screenshot su telefono e desktop: nessun overflow a 320/375/768/1280 px. Generatore: `build_sites3.py` (dati in `build_sites.py`).
- `dati/aziende.csv` e `dati/aziende.json` — elenco completo delle **42 attività** (21 Alta, 19 Media, 2 Bassa) con contatti pubblici, sito attuale, problema trovato, proposta e prossimo passo. Sono gli stessi dati del file Excel consegnato a parte (l'Excel non è in repo perché il caricamento accetta solo file di testo).

## I 21 siti pronti (priorità Alta)

| # | Azienda | Zona | Tipo | Anteprima |
|---|---|---|---|---|
| 1 | Sapori in Centro | Porlezza | Sito nuovo · Top 1 | [Apri](siti/sapori-in-centro/index.html) |
| 2 | Crotto Campo | Valsolda · Loggio | Sito nuovo · Top 2 | [Apri](siti/crotto-campo/index.html) |
| 3 | De Gusta | Carlazzo | Sito nuovo | [Apri](siti/de-gusta/index.html) |
| 4 | Armony by Genny | Porlezza | Sito nuovo · Top 9 | [Apri](siti/armony-by-genny/index.html) |
| 5 | Raimondo Hair Diffusion | Porlezza | Sito nuovo | [Apri](siti/raimondo-hair-diffusion/index.html) |
| 6 | Bar Trattoria La Cusinese | Cusino · Val Cavargna | Sito nuovo | [Apri](siti/bar-trattoria-la-cusinese/index.html) |
| 7 | Campeggio San Rocco | Valsolda · Dasio | Rifacimento | [Apri](siti/campeggio-san-rocco/index.html) |
| 8 | Sied S.r.l. | Porlezza · Carlazzo | Rifacimento | [Apri](siti/sied-srl/index.html) |
| 9 | Trattoria della Vigna | Porlezza · Begna | Sito nuovo · Top 4 | [Apri](siti/trattoria-della-vigna/index.html) |
| 10 | Il Crotto del Lago | Porlezza · Cima | Sito nuovo · Top 3 | [Apri](siti/il-crotto-del-lago/index.html) |
| 11 | Agriturismo Patch of Heaven | Claino con Osteno | Sito nuovo | [Apri](siti/agriturismo-patch-of-heaven/index.html) |
| 12 | Ristoro del Pellegrino | Valsolda · Cressogno | Sito nuovo | [Apri](siti/ristoro-del-pellegrino/index.html) |
| 13 | Alimentari Manzolini | Porlezza | Sito nuovo · Top 3 | [Apri](siti/alimentari-manzolini/index.html) |
| 14 | Pizzeria Lugano | Menaggio | Sito nuovo · Top 5 | [Apri](siti/pizzeria-lugano/index.html) |
| 15 | Ristorante La Baita | Menaggio · Paullo | Sito nuovo | [Apri](siti/ristorante-la-baita/index.html) |
| 16 | La Trattoria Costantin | Menaggio | Rifacimento | [Apri](siti/la-trattoria-costantin/index.html) |
| 17 | Hotel Riviera | Griante · Cadenabbia | Rifacimento · Top 6 | [Apri](siti/hotel-riviera/index.html) |
| 18 | B&B A Casa di Anna | Menaggio | Rifacimento · Top 10 | [Apri](siti/bb-a-casa-di-anna/index.html) |
| 19 | Lido di Lenno | Tremezzina · Lenno | Rifacimento · Top 8 | [Apri](siti/lido-di-lenno/index.html) |
| 20 | Nautic Planet | Menaggio · Tremezzo | Rifacimento · Top 7 | [Apri](siti/nautic-planet/index.html) |
| 21 | Giemme | Menaggio | Sito nuovo | [Apri](siti/giemme/index.html) |

## Come mostrare le anteprime

1. Apri `index.html` dal telefono (o attiva GitHub Pages su questa repo: Settings → Pages → branch `main`, cartella root) e scegli l'azienda.
2. Mostra al titolare la sua anteprima: nome, foto, servizi e pulsanti di contatto sono già personalizzati.
3. Spiega che foto e testi sono dimostrativi: quelli definitivi si fanno con le foto reali dell'attività e i contenuti confermati dal titolare (menu, orari, servizi).
4. Segna l'esito del contatto nel file Excel (colonne Stato contatto / Data / Esito).

## Note oneste

- Le foto sono di repertorio Unsplash (licenza libera) e vanno sostituite con le foto reali di ogni attività prima di pubblicare il suo sito.
- Telefoni, indirizzi ed email sono quelli pubblici trovati nelle schede attività il 18/12/2026. Le email segnate «da verificare» nei dati non erano in fonti pubbliche: vanno chieste al titolare.
- Orari, menu e servizi nelle anteprime sono dimostrativi e vanno confermati con ogni titolare.
- Le anteprime portano una striscia «Anteprima gratuita»: va rimossa quando il sito diventa quello ufficiale dell'azienda.

## Prossimi passi

- [x] GitHub Pages attivo: https://1mattia.github.io/siti-dintorni/ (link diretto per azienda: `siti/<nome-azienda>/`).
- [ ] Preparare le anteprime anche per le aziende priorità Media, man mano che servono.
- [ ] Per ogni cliente acquisito: dominio intestato a lui, foto reali, contenuti definitivi, scheda Google curata.
