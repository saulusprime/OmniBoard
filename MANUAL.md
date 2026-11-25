# MANUAL — Manuale dei giochi e dell'applicazione

> Manuale d'uso della piattaforma **OmniBoard** e regolamento di ogni gioco integrato.
> Ogni nuovo gioco aggiunto alla piattaforma va documentato qui seguendo il
> [modello per nuovi giochi](#modello-per-nuovi-giochi).
>
> **Ultimo aggiornamento:** 2026-11-24

---

## Indice

- [Parte 1 — Manuale dell'applicazione](#parte-1--manuale-dellapplicazione)
- [Parte 2 — Regolamento dei giochi](#parte-2--regolamento-dei-giochi)
  - [Scacchi](#scacchi)
  - [Dama italiana](#dama-italiana)
  - [Tris (Tic-Tac-Toe)](#tris-tic-tac-toe)
  - [Backgammon](#backgammon)
  - [Forza 4](#forza-4)
  - [Othello](#othello)
  - [Gomoku](#gomoku)
  - [Filetto 3D](#filetto-3d)
- [Modello per nuovi giochi](#modello-per-nuovi-giochi)

---

# Parte 1 — Manuale dell'applicazione

> ⚠️ L'applicazione è in sviluppo. Sono già disponibili: registrazione giocatori (con
> approvazione del super admin) e **login/logout**, gruppi (fondazione tramite voto),
> punteggi, classifiche, **sette giochi** (Tris, Forza 4, Dama, Scacchi, Backgammon,
> Othello, Gomoku — umano vs umano, umano vs IA/Stockfish, IA vs IA) e il **gioco a
> distanza** fra client
> diversi (sfide dalla Community, aggiornamento automatico via polling). Le partite fra
> due umani senza la spunta «a distanza» restano *hotseat*, sullo stesso schermo.

## Cos'è Scacchi

Scacchi è una piattaforma web per giocare in **due** a giochi da tavolo a turni
(scacchi, dama, tris, forza 4 e altri). Si gioca dal browser, senza installare nulla.

## Avvio e navigazione

Avvia backend e frontend (vedi [README.md](./README.md#avvio-rapido)) e apri
<http://127.0.0.1:8001/>. Il menu in alto dà accesso a: **Home**, **Giocatori**, **Gruppi**,
**Classifiche**, **Registra partita**.

## Funzionalità disponibili

### Registrazione di un giocatore (con approvazione)
Da **Giocatori → Richiedi registrazione** si invia una **richiesta** con: nome, cognome,
alias (univoco), email (univoca), password (obbligatoria, con conferma) e, facoltative,
nazionalità e regione (usate per le classifiche). La richiesta **non è subito attiva**:
**solo il super admin la accetta** dalla pagina Admin (sezione «Richieste di registrazione
in attesa», con il token super admin) oppure la respinge, eliminandola. Fino
all'approvazione il giocatore compare come «in attesa» e **non può accedere**. La password
non viene mai salvata in chiaro: in anagrafica esiste solo il suo hash (PBKDF2).

### Navigazione ad aree, Community e partite a distanza
Il portale è organizzato in **cinque aree** (navbar in alto, sul modello di chess.com):
**Gioca** (nuova partita, le tue partite, sfide, tornei, registra risultato), **Puzzle**,
**Impara**, **Guarda** (dirette, replay recenti, Arena IA) e **Community**. Ogni voce è
sia una pagina di area sia un menu a discesa (▾) con le sottopagine; sull'avatar in alto
a destra c'è il **menu profilo** (scheda, statistiche, Admin, esci) e la **campanella 🔔**
con le notifiche (il pannello le segna lette; «Tutte le notifiche» apre la pagina
dedicata). Per chi è loggato la **home è il cruscotto**: riprendi le partite, sfide in
attesa, dirette in corso e notifiche non lette.

Nelle **dirette** (area Guarda) gli spettatori possono **pronosticare la prossima
mossa** cliccando la casella dove pensano che finirà: i pronostici di tutti diventano
una **mappa di calore** sul tavoliere, aggiornata in tempo reale. Un voto a testa per
posizione (rivotare lo sposta), tutto si azzera quando la mossa vera arriva; sono
pronostici per divertimento — niente premi, mai denaro.

La pagina **Community** mostra chi è **connesso adesso** (badge verde di presenza) con il
**punteggio complessivo** su tutti i giochi (badge punti — la stessa coppia di badge
compare in alto, accanto al proprio alias). La presenza si rinnova da sola mentre si
naviga (heartbeat); chi esce o chiude il browser sparisce dalla lista entro la finestra
configurabile dall'admin («Finestra di presenza online», default 120 secondi).

Da Community, il pulsante **⚔️ Sfida** accanto a un giocatore online crea una **partita a
distanza**: tu e lo sfidato giocate **ognuno dal proprio dispositivo**. Lo sfidato trova
la partita nell'area **Gioca** («Le tue partite in corso», con l'avviso «Tocca a
te!») e sul cruscotto in home; le liste si aggiornano da sole. In una partita a distanza ogni client comanda
**solo il proprio lato**: la scacchiera si sblocca quando è il tuo turno, e mentre
l'avversario pensa compare «In attesa della mossa dell'avversario…» (l'aggiornamento è
automatico, senza ricaricare la pagina). Il server verifica ogni mossa con l'identità del
giocatore: non è possibile muovere per conto dell'avversario. Le partite a distanza si
possono creare anche da **Gioca** spuntando «Partita a distanza»; senza quella spunta la
partita fra due umani resta *hotseat* (a turni sullo stesso schermo), come sempre. Le
partite contro IA o Stockfish di giocatori diversi sono del tutto indipendenti fra loro.

### Accesso (login e logout)
Da **Accedi** (in alto a destra) si entra con **alias o email** e password. Il backend apre
una sessione con un token dedicato; la durata è un parametro di programma («Durata della
sessione di accesso», default 720 ore). A login avvenuto la barra mostra il proprio alias
(collegato alla scheda personale) e il pulsante **Esci**, che chiude la sessione. Se la
richiesta di registrazione non è ancora stata approvata, il login viene rifiutato con un
avviso esplicito. Credenziali errate producono sempre lo stesso errore generico, senza
rivelare quali account esistono.

### Gruppi e fondazione tramite voto
Da **Gruppi → Proponi un gruppo** si crea una proposta di fondazione; il proponente vota
automaticamente a favore. Quando i voti a favore raggiungono la soglia (almeno **2**), il
gruppo viene **fondato** e i votanti ne diventano membri (il proponente come *fondatore*). Le
regole di gestione del gruppo (ruoli, inviti, espulsioni) saranno definite più avanti.

### Punteggi e partite
Ogni giocatore ha un **punteggio per ciascun gioco**, che cresce giocando. Concludendo una
partita di **Tris** i punteggi dei giocatori umani si aggiornano in automatico; in più si
possono inserire risultati manualmente da **Registra partita** (vittoria +3, patta +1,
sconfitta +0). Il dettaglio dei punteggi è nella scheda del giocatore.

### Classifiche e gamification
- **Classifica universale**: somma dei punti di un giocatore su *tutti* i giochi → è la base
  della gamification.
- **Classifica per gioco**, con ambito **globale**, **nazionale** (per nazionalità) o
  **regionale** (per regione).

### Opzioni giocatore (estetica personale)
Dalla **scheda del giocatore** (Giocatori → nome), sezione «Opzioni giocatore», ciascuno
personalizza il proprio aspetto di gioco — sono preferenze personali, distinte dai
parametri di programma del super admin:

- **Tema di scacchiera e pezzi** (vale per scacchi e dama): *Classico* (scuro), *Legno*
  (marrone/crema), *Smeraldo* (verde/avorio), *Ghiaccio* (azzurro/grigio). In una partita
  fra due umani vale il tema del giocatore X. I pezzi sono sempre a **tinta piena**
  (glifi pieni per entrambi i lati); il lato chiaro porta un bordo scuro che garantisce
  la leggibilità anche sulle case chiare — i contrasti pezzo/casa rispettano la soglia
  WCAG 2.1 (≥3:1) in ogni tema.
- **Forma del proprio segno nel Tris**: al posto della X/O classica si può scegliere tra
  ✕ ✖ ★ ☆ ♥ ◆ ▲ (o la lettera dell'altro lato). Se i due giocatori scelgono lo stesso
  segno, il lato O torna automaticamente al default per mantenerli distinguibili.

Il **tavolo del Backgammon non si personalizza**: è sempre quello originale, con le 24
punte triangolari alternate su campo di legno, la barra centrale e le vasche di uscita.

### Abbandono e patta d'accordo
In partita trovi «🏳️ Abbandona» (con conferma: l'avversario vince) e — solo fra due
umani — «½ Offri patta»: l'avversario vede il banner «Ti è stata offerta la patta» con
Accetta/Rifiuta, e può rifiutare anche semplicemente muovendo. In hotseat i pulsanti
agiscono per il giocatore al tratto; a distanza ognuno agisce solo per il proprio lato
(verificato col token). Gli esiti compaiono come «(per abbandono)» e «(patta d'accordo)»
e assegnano i punti come ogni altra conclusione.

### Suggerimento mossa (hint)
In partita il pulsante «💡 Suggerimento» chiede al motore (a budget ridotto) una mossa per
il giocatore al tratto: la notazione compare accanto al pulsante e la mossa viene
evidenziata sulla scacchiera. È un aiuto **riservato ai principianti**: chi supera la
soglia di vittorie nel gioco (parametro «Hint riservato ai principianti», default 10) lo
trova negato — quindi in una partita fra esperti nessuno dei due può usarlo. È sempre
vietato nel **formato FIDE ufficiale** (e lo sarà nei tornei e campionati), e nelle
partite a distanza può chiederlo solo il giocatore al tratto.

### Badge di qualità e commentatore della partita
Negli scacchi, dopo ogni mossa (tua o dell'IA) Stockfish la giudica in background e sul
pezzo mosso compare un **simbolino in alto a destra**: 🌟 da maestro (la mossa del
motore), 👍 buona, ⚔️ aggressiva, 🐔 codarda (ritirata che perde terreno), 🤔 imprecisa,
😬 errore, 🤡 blunder. Il simbolo compare anche nel log delle mosse (col dettaglio al
passaggio del mouse). Se un **provider IA è attivo**, il widget «🎙️ Commento» aggiunge
una battuta in italiano sulle ultime mosse — il modello COMMENTA, non gioca. Interruttori
nella categoria IA («Badge di qualità sulle mosse», «Commentatore LLM»).

### La scacchiera da torneo
Scacchi e dama si giocano su una **scacchiera con cornice** in stile torneo (il
riferimento è una scacchiera in legno vera): case a filo, filetto d'intarsio
attorno al campo e — negli scacchi — **coordinate algebriche** A–H e 1–8 incise
sui quattro lati della cornice, utilissime per seguire notazione, lezioni e
analisi. La cornice segue il **tema** scelto dal giocatore (classico, legno,
smeraldo, ghiaccio) con contrasto delle coordinate verificato (WCAG 2.1); la
stessa cornice compare nelle pagine «Impara».

In partita la scacchiera offre anche: **trascinamento dei pezzi** (drag&drop, oltre
al classico clic origine→destinazione — su schermi touch compreso), **ultima mossa
evidenziata** (velo dorato su partenza e arrivo, nella dama sull'intero percorso di
presa; funziona anche nella moviola), **orientamento**: chi gioca col Nero a
distanza vede la scacchiera dal proprio lato, e il pulsante «🔄 Ruota» la gira in
qualsiasi momento (le coordinate seguono la vista); sotto la scacchiera il pannello
**pezzi catturati** con il bilancio materiale (+n per chi è avanti; nella dama il
conteggio delle pedine). Nelle partite iniziate da FEN il pannello catture resta
nascosto (il corredo di partenza non è quello standard). Dalla navbar puoi cambiare **lingua** (italiano/inglese): l'intera interfaccia
segue la scelta — navigazione, partita, community, arena, classifiche, lezioni e
pagine admin. Anche i **dati del server** seguono la
lingua: messaggi d'errore, nomi delle aperture (nomenclatura inglese standard:
«Difesa Siciliana» → «Sicilian Defence»), avvisi anti-tilt, profilo
scacchistico ed etichette dei parametri admin. Anche i **contenuti delle
lezioni** (titoli, passi, consegne) sono tradotti editorialmente, e la voce
sintetica che li legge cambia con la lingua (voce italiana o inglese).
I giochi sono **accessibili da tastiera**: Tab entra nella scacchiera, le frecce
spostano il fuoco tra le caselle (seguono l'orientamento della vista), Invio o
Spazio selezionano e muovono; ogni casella annuncia allo screen reader la sua
coordinata e il pezzo che la occupa («e4, pedone bianco»), e i cambi di turno,
gli esiti e le offerte di patta vengono annunciati automaticamente.
L'interfaccia è **responsive**: su
telefono la scacchiera si rimisura da sola per entrare nello schermo (anche
ruotando il dispositivo), il log delle mosse scende sotto la scacchiera, le
tabelle lunghe (classifiche, community, arena) scorrono in orizzontale e i
pezzi si muovono col dito (trascinamento o tocco). Quando un pedone
promuove, la scelta del pezzo avviene in un **pannello grafico** sopra la
scacchiera (donna, torre, alfiere, cavallo nei colori del tuo tema): clicca il
pezzo, oppure premi q/r/b/n; un clic fuori dal pannello (o Esc) annulla la mossa.

### Partire da una posizione (FEN)
Al setup di una partita di scacchi puoi incollare una **FEN** nel campo «Posizione
iniziale»: la partita parte da lì (studio di un finale, sparring su una posizione,
riprendere una partita famosa). La posizione viene **validata dal motore** (devono
esserci i due re, il giocatore senza il tratto non può essere sotto scacco, la
posizione non può essere già conclusa). **X resta il Bianco**: se la FEN dà il
tratto al Nero, la prima mossa spetta al lato O. Moviola, analisi, commento,
Stockfish e patta per ripetizione ripartono tutti dalla posizione data.

### Le mosse dell'IA e la coda di lavoro
Le mosse dell'IA si calcolano in una **coda con pochi worker** (parametro
`ai.workers`, default 2): se molte partite aspettano l'IA nello stesso momento,
si mettono in fila invece di rallentarsi a vicenda. Al **riavvio del server**
le partite rimaste al turno dell'IA ripartono da sole. Il super admin può
osservare la coda su `GET /admin/jobs`.

### Rating Elo e stagioni
Ogni giocatore ha un **rating Elo per gioco** (partenza 1500), aggiornato alla
fine di ogni partita **fra due giocatori umani** — contro le IA il rating non si
muove (le IA hanno la loro classifica nell'Arena; restano i punti). Il K è
adattivo come nella prassi FIDE: nelle prime 30 partite il rating si assesta in
fretta (K=40, marcato «?» = provvisorio), poi si stabilizza (K=20, e K=10 sopra
i 2400). La pagina **Classifiche** mostra la graduatoria Elo del gioco scelto
(con il picco personale); la scheda giocatore riporta i tuoi rating. Il super
admin può aprire una **nuova stagione** cambiando il parametro `elo.season`:
tutti ripartono da 1500 e le stagioni passate restano consultabili.

### Gettoni 🪙 (valuta virtuale)
Ogni giocatore accumula **gettoni**, una valuta puramente virtuale — **mai
convertibile in denaro** — pensata per le funzioni sociali future (pronostici da
spettatori, ricompense per i creatori). Si guadagnano: **finendo una partita**
(vittoria, patta o anche sconfitta «di partecipazione», ma solo oltre una soglia
minima di mosse: abbandonare subito non frutta nulla), **risolvendo un puzzle
per la prima volta** e **completando una lezione** del tutorial. Gli importi
sono parametri del super admin (categoria Punteggio). Il **saldo** è visibile
sulla scheda di ogni giocatore (pill 🪙); sul **proprio** profilo compare anche
l'estratto conto con le causali. Ogni premio è accreditato una volta sola: ripetere
lo stesso puzzle o la stessa lezione non raddoppia nulla.

### Arena IA: classifica dei concorrenti e tornei
La pagina «**Arena IA**» risponde alla domanda *quale IA gioca meglio?* Ogni
concorrente IA (livelli del motore locale, preset di Stockfish, provider remoti)
ha un **rating Elo per gioco** (partenza 1500, K=32) aggiornato a ogni partita
**IA-contro-IA** conclusa — le partite contro gli umani non toccano l'Elo.

Con «Nuovo torneo» scegli da 2 a 8 concorrenti e avvii un **girone all'italiana**
(opzionale andata e ritorno a colori invertiti): il server gioca le partite una
alla volta in background; la pagina del torneo mostra classifica del girone e
partite man mano che finiscono, e ogni partita resta nello storico con moviola,
analisi e PGN. Nota: un concorrente non configurato (Stockfish assente, provider
senza token) gioca col ripiego locale — `last_ai_source` nella sessione dice chi
ha giocato davvero.

### Moviola, note, analisi post-partita ed export GIF
A partita conclusa, sotto il log delle mosse compare la **Moviola**: con ⏮ ◀ ▶ ⏭ (o
cliccando una mossa nel log) ti muovi avanti e indietro nel tempo di gioco, posizione per
posizione. Su ogni mossa puoi scrivere una **nota** («💾 Salva nota»): le note vengono
salvate **dentro lo storico della partita** e ricompaiono nella moviola e nella scheda
del giocatore. Con «🎞️ Esporta GIF» scarichi l'**intera partita come GIF animata** (un
fotogramma per posizione; scacchi, dama, Tris, Forza 4, Othello e Gomoku). Negli scacchi «📄 **Esporta
PGN**» scarica la partita in formato **PGN standard** (tag `White`/`Black`/`Result`,
mosse in notazione algebrica SAN, le tue note come commenti `{…}`): si apre con
qualunque programma di scacchi. Le partite iniziate da FEN hanno i tag `SetUp`/`FEN`.

Negli scacchi, con un provider IA attivo, il pulsante «🎓 **Spiegami questa
mossa**» chiede al modello di spiegare in parole semplici la mossa su cui è ferma
la moviola — cosa fa e perché è buona o cattiva — usando i dati già calcolati
(valutazione del motore, mossa preferita, badge di qualità, apertura, la tua
eventuale nota). La spiegazione viene **salvata nello storico della mossa**: la
ritrovi ripassando dalla moviola, senza nuove chiamate al modello. Interruttore
nella categoria IA; il modello spiega soltanto, non gioca.

### Puzzle
La pagina «🧩 **Puzzle**» (navbar) propone posizioni da risolvere: **matti
autoriali** e — la parte migliore — puzzle **generati dai blunder delle tue
partite analizzate** («Genera puzzle dai tuoi errori»): la posizione dopo un
grave errore diventa un «trova il colpo», con la confutazione verificata dal
motore. Clicca origine e destinazione: la risposta dell'avversario (se la linea
continua) arriva da sola; se il tema chiede il matto, **ogni matto vale** anche
se diverso dalla soluzione ufficiale. Da loggato i progressi (risolto/tentato)
si salvano e compaiono nell'elenco; i filtri per tema aiutano a esercitarsi
mirato.

### Statistiche avanzate e mosse geniali
Dalla scheda giocatore, «📊 **Statistiche avanzate**» apre il cruscotto: per ogni
gioco punti, Elo, vinte/patte/perse e **serie di vittorie** (migliore e in
corso); per gli scacchi il rendimento per colore, la precisione dalle analisi,
**come finiscono le tue partite** (matto, tempo, abbandono, accordo,
ripetizione), le **prestazioni per cadenza** (senza orologio, Blitz, Rapid,
Classical, FIDE — con la precisione dove le partite sono analizzate) e il
conteggio dei badge di qualità. In fondo, la **raccolta delle
mosse geniali**: ogni tua mossa 💎 «geniale» (una mossa forte che **sacrifica
materiale**, riconosciuta dal motore) o 🌟 «da maestro», con lo **scatto della
posizione**, l'avversario, l'esito e il collegamento che apre la moviola
**esattamente su quella semimossa**; filtri per tipo e per pezzo.

### Anti-tilt e bias ricorrenti
Se stai infilando **sconfitte rapide una dietro l'altra** (o perdi giocando
peggio del tuo solito, quando le partite sono analizzate), la pagina «Gioca» ti
accoglie con un invito alla pausa e un esercizio consigliato — un avviso
**gentile**, mai un ostacolo. Il super admin può attivare la versione severa
(`tilt.block`): con quella, una nuova partita di scacchi aspetta la fine del
raffreddamento. Le partite in corso non vengono mai toccate.

Nella scheda giocatore, la sezione «**Bias ricorrenti**» elenca i pattern
misurati sul tuo storico: *donna precoce*, *re in centro* (arrocco tardivo o
assente), *coazione alla cattura* (blunder che sono quasi sempre catture),
*monotonia in apertura*. Servono almeno 5 partite perché un pattern faccia
testo.

Negli scacchi c'è anche «🔬 **Analizza la partita**»: Stockfish valuta ogni posizione e
marca gli errori nel log — **??** blunder (≥ 2 pedoni persi), **?** errore (≥ 1),
**?!** imprecisione (≥ 0,5) — con la mossa che il motore preferiva e un grafico
dell'andamento (valutazione dal punto di vista del Bianco). L'analisi si calcola una
volta sola e resta salvata con la partita; il tempo per posizione è un parametro admin
(«Analisi post-partita: tempo per posizione»).

### Sparring: quanto è forte il motore interno?
Nella pagina **Admin**, la sezione «🥊 Sparring» fa giocare il **motore interno contro
Stockfish a Elo simulato noto** (Atena 2700 … Pan 1400), a colori alternati. Dal
punteggio si stima l'**Elo del motore interno** (con margine: poche partite = stima
grossolana). Il match gira in background: ricarica la pagina per seguire lo stato.

### Impara: l'istruzione guidata
La sezione **Impara** (in alto) contiene lezioni guidate passo per passo: un corso di
scacchi in sette lezioni (la scacchiera, il pedone, torre e alfiere, il cavallo, donna e
re, le mosse speciali, il primo scacco matto), le basi della dama e del Tris. Ogni passo
mostra una **posizione preimpostata** sulla stessa scacchiera delle partite, evidenzia le
caselle importanti e — quando c'è una **mossa da provare** — la verifica subito: clicca il
pezzo e poi la destinazione (nel Tris basta la casella). Il pulsante **🔊** legge la
spiegazione ad alta voce nella lingua dell'interfaccia (voce italiana o inglese del
servizio TTS); con «voce automatica» ogni passo viene letto da solo. Con l'interfaccia
in inglese anche i contenuti (titoli, spiegazioni, consegne) arrivano tradotti. Se hai effettuato l'accesso i **progressi si salvano**: dalla
pagina Impara riprendi dal passo raggiunto e le lezioni completate restano spuntate.
Le lezioni sono consultabili anche senza account (senza salvataggio).

### Voce sintetica (TTS) e gestione delle lingue
Il backend espone un servizio di **sintesi vocale locale** (`GET /tts?text=…&lang=it|en`),
usato dalla sezione di istruzione guidata: nessun cloud, tutto su CPU. Ogni
**lingua ha la sua voce**, configurabile dal super admin (categoria «Voce», formato
`motore:voce`): **italiano con Piper** (`piper:it_IT-paola-medium`, la voce si scarica da
HuggingFace al primo uso) e **inglese con KittenTTS** (`kitten:expr-voice-2-f`). Ogni
frase viene sintetizzata **una volta sola**: i WAV restano in cache su disco e le
richieste successive sono immediate. Nella pagina **Admin** una card mostra lo stato per
lingua con un'**anteprima audio** riproducibile.

Se un motore non è disponibile il servizio risponde con un errore chiaro e il resto
dell'applicazione non ne risente. Nota di licenza: Piper (`piper-tts`) è **GPL-3** e per
questo è una dipendenza **opzionale** — si abilita esplicitamente con `make piper`
(oppure `pip install piper-tts` nel venv); senza, l'italiano risponde 503 e l'inglese
continua a funzionare.

### Super admin (parametri di programma)
Dal menu **Admin** si accede all'interfaccia di amministrazione, dove **tutti i parametri**
del programma sono modificabili: nome del sito, abilitazione delle registrazioni, punti per
vittoria/patta/sconfitta, voti minimi per fondare un gruppo, ritardo della mossa dell'IA,
numero massimo di partite consecutive, ecc. I parametri sono raggruppati per categoria; per
salvare una modifica occorre inserire il **token super admin** (configurato sul server con la
variabile `ADMIN_TOKEN`). Le modifiche hanno effetto immediato.

### Aspetto: animazione delle mosse ed effetto sonoro
Nella pagina di gioco ogni mossa è **visualizzata per intero**, lungo il suo percorso
reale: il **cavallo** percorre la sua "L" (prima il lato lungo, poi quello corto); nella
dama le **prese multiple** avvengono salto per salto, e ogni pedina catturata sparisce
nel momento in cui viene scavalcata; nelle **promozioni** (dama e scacchi) prima si muove
il pezzo originale, poi — all'arrivo — si trasforma in dama/donna con un piccolo "pop";
il pezzo catturato resta sulla casella finché chi cattura non ci atterra sopra. L'arrocco
anima re e torre insieme; nel Forza 4 la pedina *cade* nella colonna; nel Tris il simbolo
compare con un "pop". Ogni mossa è accompagnata da un **effetto sonoro** discreto, più
grave quando c'è una cattura — il suono è sintetizzato dal browser (WebAudio): non viene
scaricato alcun file. Nota: i browser attivano l'audio solo dopo il primo click sulla
pagina. La durata configurata (`ui.anim_ms`) vale **per segmento** di percorso.

Dal super admin (categoria **Aspetto**) si personalizzano: la **durata dell'animazione**
(`ui.anim_ms`, millisecondi; 0 = pezzi che si spostano all'istante), l'**abilitazione del
suono** (`ui.sound_enabled`) e il **volume** (`ui.sound_volume`, 0-100). Le modifiche hanno
effetto al ricaricamento della pagina di gioco.

Ogni mossa dell'**IA** rispetta inoltre un **ritardo minimo dalla mossa precedente**
(`ai.watch_pace_ms`, categoria IA, default 1000 ms; 0 = nessuno): la risposta non arriva
mai "incollata" alla tua mossa, le partite IA-vs-IA si guardano una mossa alla volta, e la
prima mossa compare solo dopo che la scacchiera è stata disegnata. Senza questo ritmo le
mosse di libro sarebbero istantanee. Con l'orologio attivo la pausa non consuma il tempo
dei giocatori (è "dell'arbitro").

### Provider IA (login verso Qwen, Claude, OpenAI…)
Dalla pagina **Provider IA** (pulsante in cima alla pagina Admin, oppure `/admin/ia/`) si
configurano i servizi di intelligenza artificiale **senza toccare il file `.env`**. Per ogni
provider (Qwen, Claude/Anthropic, OpenAI) si imposta l'endpoint, il modello e il **token/API key**,
e si sceglie quale provider è **attivo** (oppure «Nessuno» per usare solo il giocatore locale).
Il pulsante **«Verifica connessione»** prova le credenziali con una chiamata minima. Anche qui il
salvataggio richiede il **token super admin**. Per sicurezza il token del provider **non viene
mai rimostrato**: se è già impostato compare l'etichetta «configurato» e lasciando il campo vuoto
si conserva quello esistente. Se nessun provider attivo ha un token valido, l'IA gioca in
**locale** (minimax con potatura alpha-beta).

## Concetti generali di gioco

- **Due giocatori.** Ogni partita è tra due giocatori.
- **Turni.** Si alternano le mosse; in alcuni giochi esiste un giocatore che muove per primo.
- **Mosse legali.** L'interfaccia proporrà solo mosse valide; il server sarà l'arbitro finale
  (quando il motore di gioco sarà collegato).
- **Esito.** Vittoria, sconfitta o patta, secondo le regole del gioco.

---

# Parte 2 — Regolamento dei giochi

## Scacchi

**Giocatori:** 2 (Bianco e Nero). **Tavoliere:** 8×8 (64 caselle).
**Obiettivo:** dare **scacco matto** al re avversario.

### Disposizione iniziale
Ogni giocatore dispone di: 1 re, 1 donna, 2 torri, 2 alfieri, 2 cavalli, 8 pedoni.
Il Bianco muove per primo. La casella in basso a destra è chiara («bianco a destra»); la donna
va sulla casella del proprio colore («donna sul suo colore»).

### Movimento dei pezzi
- **Re:** una casella in qualsiasi direzione.
- **Donna:** in linea retta (orizzontale, verticale, diagonale) per qualsiasi distanza.
- **Torre:** in orizzontale e verticale per qualsiasi distanza.
- **Alfiere:** in diagonale per qualsiasi distanza.
- **Cavallo:** a «L» (2+1 caselle); è l'unico pezzo che scavalca gli altri.
- **Pedone:** avanza di una casella (due dalla posizione iniziale); cattura in diagonale.

### Mosse speciali
- **Arrocco:** mossa congiunta di re e torre, se nessuno dei due si è mosso, non ci sono pezzi
  fra loro, il re non è sotto scacco e non attraversa caselle attaccate.
- **En passant:** cattura speciale di un pedone avversario che è appena avanzato di due caselle.
- **Promozione:** un pedone che raggiunge l'ultima traversa viene promosso (di norma a donna).

### Fine della partita
- **Scacco matto:** il re è sotto attacco e non esistono mosse legali → vittoria.
- **Stallo (patta):** il giocatore di turno non ha mosse legali ma non è sotto scacco.
- **Altre patte:** materiale insufficiente, triplice ripetizione, regola delle 50 mosse,
  accordo tra i giocatori.

### Come giocarci nell'app
Dal menu **Gioca** scegli **Scacchi** e imposta i due lati (umano o IA). Clicca un tuo pezzo:
l'app evidenzia le case raggiungibili; clicca la destinazione per muovere. Arrocco (muovi il re
di due case), en passant e promozione sono gestiti automaticamente; in caso di promozione l'app
chiede quale pezzo (Donna/Torre/Alfiere/Cavallo). Durante la partita viene mostrato il **nome
dell'apertura** riconosciuta (es. *Partita Italiana*, *Difesa Siciliana*, *Partita Scozzese*).

### Libro di aperture personalizzato (testo o PGN)
La variabile `CHESS_BOOK_FILE` può puntare a un file che ESTENDE il libro incorporato.
Due formati, riconosciuti automaticamente: **testo semplice** (una riga per linea:
`Nome apertura: e2e4 e7e5 …`) oppure **PGN** (estensione .pgn o tag `[Event …]`): ogni
partita del PGN diventa una linea di libro — le prime 16 semimosse, tradotte dalla
notazione abbreviata (SAN) rigiocandole col motore; il nome viene dai tag Opening/ECO
o da Bianco–Nero. Puoi quindi importare il tuo repertorio o partite di maestri e l'IA
le giocherà in apertura (anche come aperture-bersaglio). In più `CHESS_POLYGLOT_BOOK`
può puntare a un libro **Polyglot (.bin)** — il formato standard dei libri scaricabili
in rete: viene interrogato per chiave Zobrist quando il libro interno non copre la
posizione, con scelta proporzionale ai pesi delle mosse.

### Conformità al regolamento FIDE
Verifica sistematica del motore contro le *Laws of Chess* FIDE (handbook.fide.com, cap. E01),
eseguita il 2026-07-07.

**Conforme:**

| Regola | Articolo | Note |
|---|---|---|
| Movimento dei pezzi, scacco, matto, stallo | 3, 5.1-5.2 | legalità = mossa applicata + verifica del re |
| Arrocco | 3.8.2 | re non sotto scacco, case di transito del re non attaccate, b1/b8 solo libera (come da regola), torre e diritti verificati |
| En passant | 3.7.4 | valido solo alla mossa immediatamente successiva al doppio passo |
| Promozione | 3.7.5 | scelta fra Donna/Torre/Alfiere/Cavallo |
| Posizione morta per materiale | 5.2.2 | K vs K, K+minore vs K, soli alfieri sulla stessa tinta (di uno o entrambi i lati); Re+2C correttamente NON dichiarata (matto d'aiuto possibile) |
| Triplice ripetizione | 9.2 | chiave completa: posizione + tratto + diritti arrocco + en passant |
| Regola delle 50 mosse | 9.3 | contatore azzerato su spinta di pedone o cattura |
| Tempo e bandierina | 6.x, 6.9 | orologi per categoria, incremento Fischer, formato FIDE 90′+30″; alla bandierina patta se l'avversario non può dare matto con alcuna serie di mosse (`cannot_mate`) |

**Semplificazioni dichiarate** (scelte di piattaforma, comuni ai siti di gioco online):

- Ripetizione e 50 mosse sono dichiarate **d'ufficio** al primo raggiungimento (la FIDE le
  prevede *su richiesta*, con dichiarazione automatica solo alla 5ª ripetizione e alla 75ª
  mossa — art. 9.6): evita le partite infinite.
- ~~Bandierina solo col re nudo~~ → ora **fedele all'art. 6.9**: alla caduta della
  bandierina (e all'abbandono) è patta se l'avversario non può dare matto con *alcuna*
  serie di mosse legali, valutato con la teoria dei matti d'aiuto su base materiale
  (impossibile solo con re nudo, re+cavallo contro re nudo, o soli alfieri sulla stessa
  tinta da entrambe le parti — re+due cavalli PUÒ vincere a tempo).
- Le posizioni morte **non riconducibili al solo materiale** (es. blocchi totali di pedoni)
  non vengono rilevate: l'art. 5.2.2 pieno richiederebbe un'analisi dedicata.
- **Abbandono** (art. 5.1.2) e **patta d'accordo** (art. 9.1): implementati — pulsanti
  «🏳️ Abbandona» e «½ Offri patta» in partita; l'offerta resta pendente finché
  l'avversario non risponde (anche muovendo: la mossa vale come rifiuto); contro
  l'IA l'accordo non è disponibile; se chi abbandona lascia l'avversario col re
  nudo, l'esito è patta (stessa semplificazione della bandierina).

### Tecniche di apertura
L'app riconosce le aperture dal **libro integrato** — oltre 70 linee con le varianti
principali: Italiana (Giuoco Piano, Evans), Spagnola (chiusa, aperta, Berlinese, di cambio),
Scozzese, Petroff, gambetti di Re e Danese, Siciliana (Najdorf, Dragone, Sveshnikov,
Taimanov, Kan, Alapin, Rossolimo…), Francese (avanzata, Tarrasch, Winawer), Caro-Kann
(classica, Panov), Scandinava, Alekhine, Pirc, Gambetto di Donna (rifiutato, accettato,
Tarrasch), Slava e Semi-Slava, Catalana, Londra, Colle, Est-Indiana, Nimzo, Grünfeld,
Ovest-Indiana, Benoni, Benko, Olandese, Inglese, Réti e altre. Il nome mostrato diventa più
specifico man mano che la variante si delinea (es. *Difesa Siciliana* → *Siciliana Najdorf*).

L'**IA segue le linee di libro** nelle prime mosse — il libro è indicizzato **per posizione**,
quindi funziona anche nelle **trasposizioni** (stessa posizione raggiunta con un ordine di
mosse diverso) — e poi prosegue con la propria ricerca. Il libro si può **estendere senza
toccare il codice**: imposta `CHESS_BOOK_FILE` nel `.env` con il percorso di un file di testo
(una linea per riga, `Nome apertura: e2e4 e7e5 …`). *Nota:* non è ancora gestita la patta per
**triplice ripetizione**.

### L'orologio di gioco (cadenze di torneo)
Per gli scacchi, al setup della partita puoi attivare l'**orologio**: ogni giocatore ha un
tempo totale che scorre solo durante il proprio turno; chi lo esaurisce **perde per tempo**
(«caduta della bandierina») — è patta se all'avversario resta il re nudo. La partita
termina inoltre **patta per triplice ripetizione**: alla terza occorrenza della stessa
posizione (stesso tratto e stessi diritti di arrocco/en passant) il server la dichiara
d'ufficio, mostrando «Patta (triplice ripetizione)». Le categorie:

| Categoria | Tempo a testa | Note |
|---|---|---|
| **Blitz / Lampo** | meno di 15′ (es. 3′+2″) | minuti configurabili 1–14 |
| **Rapid / Rapido** | 15–60′ | minuti configurabili |
| **Classical / Classico** | oltre 60′ | minuti configurabili 61–600 |
| **FIDE ufficiale** | 90′ + 30″ a mossa | +30′ dopo la 40ª mossa; parametri fissi |

Per Blitz, Rapid e Classical puoi attivare l'**incremento Fischer** (o *bonus*): a ogni
mossa completata l'orologio riaccredita un numero fisso di secondi (es. 3″ o 5″,
configurabile 0–60). La notazione `3′+2″` significa «3 minuti a testa più 2 secondi a
mossa». Il formato FIDE ha già il suo incremento di 30″ e non è personalizzabile.

In partita i due orologi compaiono sopra la scacchiera: quello del giocatore al tratto è
evidenziato e sotto i 30 secondi diventa rosso. L'arbitro è il **server**: il tempo viene
scalato a ogni mossa e la bandierina viene constatata anche se nessuno muove più. Contro
l'IA anche il suo orologio scorre mentre pensa (il tempo di riflessione viene limitato
automaticamente perché non perda per tempo).

### L'IA degli scacchi (motore)
Finita l'apertura, l'IA usa un **motore di ricerca dedicato** (alpha-beta con *iterative
deepening*, *transposition table* e *quiescence search*) che **analizza la scacchiera in
profondità mossa dopo mossa**: valuta materiale, posizione dei pezzi, struttura dei pedoni,
sicurezza del re e altro, trova matti e combinazioni forzate ed evita di lasciare pezzi in presa.
Il tempo di analisi per mossa è regolabile dal super admin (parametro *Tempo di analisi del
motore scacchi*, default 2 secondi): più tempo = gioco più forte. Per gli scacchi il motore locale
è preferito a un eventuale provider IA remoto perché più forte.

### I quattro tipi di avversario
Al setup della partita ogni lato (X e O) può essere di **quattro tipi**:

- **Umano** — un giocatore registrato (sullo stesso schermo, o a distanza — vedi Community).
- **Motore locale a livelli** — il motore di gioco interno, calibrato su uno dei
  **cinque livelli di difficoltà** (voci «Motore — …»). Ogni livello fissa il tempo
  di riflessione e il *jitter* (quanto il motore può allontanarsi dalla mossa
  migliore: a jitter alto commette errori "umani"), e **scavalca il provider IA
  remoto** — «Novizio» significa motore debole, non un modello a piena forza. I
  livelli sotto il Maestro sono esclusi dal pondering (la TT ponderata li
  rinforzerebbe).

  | Livello | Carattere | Tempo/mossa | Jitter (centipedoni) |
  |---|---|---|---|
  | **Maestro** | piena forza | `ai.engine_ms` globale | 0 |
  | **Esperto** | forte | 1,2 s | 15 |
  | **Medio** | da circolo | 0,5 s | 60 |
  | **Apprendista** | facile | 0,2 s | 150 |
  | **Novizio** | per imparare | 0,1 s | 300 |
- **IA via API** — la mossa viene chiesta a un modello remoto. Puoi scegliere il
  **concorrente specifico** («IA — Claude (Anthropic)», «IA — Gemini (Google)»,
  «IA — Grok (xAI)», «IA — Qwen», «IA — OpenAI»: una voce per ogni provider del
  catalogo, ognuno con la propria configurazione e il proprio token nella pagina
  *Provider IA*), oppure la voce generica «IA via API (provider attivo)» che usa il
  provider scelto globalmente dal super admin. I token dei provider sono
  **cifrati a riposo** nel database (chiave `TOKENS_KEY` in `.env`, o derivata dal
  token super admin) e non vengono mai rimostrati; se la chiave di cifratura
  cambia, la pagina Provider IA segnala i token **da reinserire**. Un **circuit
  breaker** protegge le partite: dopo 3 errori consecutivi di un provider (rete,
  quota) le chiamate remote si sospendono per ~2 minuti (gioca subito il
  ripiego locale, senza attese) e riprendono da sole alla prima sonda riuscita —
  la pagina Provider IA mostra «⛔ sospeso» e «Verifica connessione» fa da sonda
  manuale. Soglie regolabili (categoria IA). I due lati possono avere **concorrenti
  diversi** (es. Claude contro Gemini). Le voci senza token sono segnalate («token
  mancante»): funzionano comunque, ma gioca il **giocatore locale** al posto del
  modello remoto (stesso ripiego in caso di errore di rete).
- **Stockfish (motore)** — il celebre motore open source con valutazione neurale (NNUE),
  se installato sul server (`brew install stockfish` / `apt install stockfish`). Si sceglie
  uno dei **sei livelli preconfigurati**, dal più forte al più debole:

  | Livello | Difficoltà | Elo simulato | Tempo/mossa |
  |---|---|---|---|
  | **Zeus** | Extreme | piena forza | 4 s |
  | **Atena** | Master | 2700 | 2,5 s |
  | **Apollo** | Champion | 2350 | 1,8 s |
  | **Ares** | Expert | 2000 | 1,2 s |
  | **Hermes** | Middle | 1700 | 0,8 s |
  | **Pan** | Learner | 1400 | 0,5 s |

  L'Elo simulato usa `UCI_LimitStrength` di Stockfish: il modo più realistico di giocare
  contro un "umano" di quella forza. Il percorso del binario resta quello globale del
  super admin (categoria *Stockfish*), dove esistono anche i parametri manuali usati
  quando una sessione non specifica il livello. Se il binario non c'è, ripiega sul
  motore interno.

In partita, sotto il nome dei giocatori è indicato il tipo di ciascun lato; la partita non
si blocca mai: qualunque problema dell'avversario scelto fa subentrare il giocatore locale.

#### Come verificare che Stockfish sia installato e usato davvero
1. **Installazione**: `brew install stockfish` (o binario ufficiale da stockfishchess.org
   reso eseguibile). Prova rapida da terminale: `echo uci | stockfish` deve stampare
   `uciok`.
2. **Verifica dall'app**: pagina **Admin** → pulsante **«Verifica Stockfish»** (col token
   super admin): riporta nome e versione del motore, la mossa di prova e il **percorso
   risolto** (parametro `stockfish.path` → variabile `STOCKFISH_PATH` → ricerca nel PATH).
3. **In partita**: sotto la scacchiera compare **«Ultima mossa IA: …»** — se dice
   *Stockfish* ha giocato il motore; *libro aperture* è normale nelle prime mosse; se dice
   *motore interno* o *minimax locale* è scattato il ripiego (binario non trovato o in
   errore: ricontrolla il punto 2).

### Modello dell'avversario
Quando l'IA affronta un giocatore umano, analizza lo **storico delle sue partite di scacchi** per
individuarne **schemi e debolezze**: aperture giocate e relativo rendimento, fragilità tattica
(sconfitte rapide), tendenza alla patta, tenuta nei finali. In base al profilo **adatta il proprio
stile**: più **aggressiva** contro chi crolla presto, più **anti-patta** (evita le semplificazioni)
contro chi pareggia spesso. In apertura fa anche **apertura-bersaglio**: tra le linee del
proprio libro preferisce quelle che portano nelle **aperture in cui l'avversario rende
peggio** (le «debolezze» del profilo, calcolate sul suo storico); se la posizione non lo
consente, la scelta torna normale su tutto il libro. C'è anche la **stima delle blunder**:
il pulsante «🔬 Analizza lo storico» nella scheda del giocatore fa rianalizzare al motore le
sue partite non ancora analizzate; il profilo aggrega i risultati in una sezione
«Precisione» (perdita media in centipedoni per mossa, blunder/errori/imprecisioni) e — con
un campione sufficiente (≥ 20 mosse analizzate) — chi commette molti blunder affronta un'IA
ancora più aggressiva. Il profilo è consultabile nella scheda del giocatore (pannello
«Profilo scacchistico») ed è ciò che l'IA usa per prepararsi all'avversario.

---

## Dama italiana

**Giocatori:** 2. **Tavoliere:** 8×8, si gioca sulle caselle scure. **Pedine:** 12 per parte.
**Obiettivo:** catturare o bloccare tutte le pedine avversarie.

### Regole principali (variante italiana / FID)
- Le pedine muovono in diagonale in avanti di una casella.
- La **cattura** avviene saltando una pedina avversaria adiacente con casella libera oltre.
- La cattura è **obbligatoria**; tra più prese valgono le **precedenze FID complete**,
  in cascata: 1) la presa che cattura **più pezzi**; 2) a parità, si prende **con la
  dama**; 3) a parità, la presa che cattura **più dame**; 4) a parità, la linea che
  **incontra prima una dama**; 5) a parità residua, scelta libera.
- Una pedina **non** può catturare una dama (regola tipica della variante italiana).
- Raggiungendo l'ultima traversa la pedina diventa **dama** e può muovere/catturare anche
  all'indietro.

### Fine della partita
Vince chi cattura tutte le pedine avversarie o lascia l'avversario senza mosse legali.
La **triplice ripetizione** della stessa posizione (possibile solo con le dame in
campo) è **patta**, dichiarata d'ufficio dal server come negli scacchi: i finali
dama-contro-dama non durano all'infinito.

### Come giocarci nell'app
Dal menu **Gioca** scegli **Dama italiana** e imposta i due lati (umano o IA). Clicca una tua
pedina (Bianco = ⛀/⛁, Nero = ⛂/⛃): l'app evidenzia le destinazioni possibili; clicca la
casella di arrivo per muovere. Quando è disponibile una **cattura** la mossa è obbligatoria e
l'app propone solo le catture (col massimo numero di prese). Contro l'IA la risposta avversaria
compare con un breve ritardo.

L'avversario IA usa un **motore dedicato** (ricerca alpha-beta con approfondimento
iterativo ed estensione delle catture): rispetta il budget di tempo dei parametri IA
e i livelli di difficoltà del setup («Motore — Novizio» sbaglia apposta anche a dama).

> Nota: esistono diverse varianti di dama (italiana, inglese/checkers, internazionale).
> Questa sezione descrive la **dama italiana**; eventuali altre varianti integrate saranno
> documentate separatamente.

---

## Tris (Tic-Tac-Toe)

**Giocatori:** 2 (X e O). **Tavoliere:** 3×3.
**Obiettivo:** allineare tre dei propri simboli in orizzontale, verticale o diagonale.

### Regole
- I giocatori, a turno, posizionano il proprio simbolo in una casella libera.
- Vince chi completa per primo una fila di tre.
- Se la griglia si riempie senza allineamenti, la partita è **patta**.

### Come giocarci nell'app
Dal menu **Gioca** scegli chi controlla **X** (muove per primo) e **O**: ogni lato può essere
un giocatore **umano** oppure l'**IA**. Per giocare in due, imposta entrambi i lati su «Umano»
(si gioca a turni sullo stesso schermo). Clicca una casella libera per muovere; se l'avversario
è l'IA, risponde subito. A fine partita i punteggi dei giocatori umani vengono aggiornati.
L'IA può usare un **provider remoto** (Qwen, Claude o OpenAI, configurato in *Provider IA*); se
nessuno è attivo o configurato, gioca una strategia locale ottimale (imbattibile a Tris). Quando
muove l'IA, la sua mossa compare con un piccolo
**ritardo** e un'**animazione** (durante l'attesa vedi «L'IA sta pensando»). Se imposti
**entrambi i lati come IA**, puoi indicare un numero di **partite consecutive** (es. 100):
l'app le gioca tutte e mostra il riepilogo (vittorie X, vittorie O, patte).

Durante la partita, accanto alla scacchiera, un **widget** mostra il **log delle mosse**
(es. «X → b2»). A fine partita il log viene salvato nello **storico di entrambi i giocatori**:
lo trovi nella scheda di ciascun giocatore, sezione «Storico partite», con l'esito e il
dettaglio delle mosse.

---

## Backgammon

**Giocatori:** 2. **Tavoliere:** 24 punte; 15 pedine a testa. **Dadi:** 2 (i doppi valgono
quattro mosse). X percorre il tavoliere verso le punte basse (casa 1–6), O verso le alte.

- A ogni turno il **server tira i dadi** (arbitro imparziale: nessun client può scegliere
  o ripetere il tiro; il tiro compare nel log, es. «🎲 5-3»).
- **Un dado = una mossa** di una pedina; il turno continua finché restano dadi giocabili,
  poi passa (anche da solo, se nessun dado è giocabile).
- Una punta con **2+ pedine avversarie è bloccata**; una pedina avversaria **singola**
  viene **colpita** e va sulla **barra** (nel log: asterisco, es. «13/8*»).
- Chi ha pedine sulla barra **deve rientrarle** prima di ogni altra mossa (nel campo
  avversario, col valore del dado).
- **Uscita** (bear-off): solo con tutte le 15 pedine nella propria casa; dado esatto,
  oppure maggiore solo dalla punta occupata più lontana. **Vince chi porta fuori tutte
  e 15 le pedine.**

### Come giocarci nell'app
Dal menu **Gioca** scegli **Backgammon**. La riga sopra il tavoliere mostra i **dadi da
giocare**; clicca una tua pedina (le mosse possibili si illuminano) e poi la destinazione.
Le colonne laterali del tavoliere sono la **barra** (B) e l'**uscita** (U). Le punte sono
**numerate** attorno al tavoliere (13-24 in alto, 12-1 in basso, dal punto di vista del
Bianco) come nella notazione del log («13/8»); lo screen reader legge ogni casella come
«punta N» con il conteggio delle pedine. Contro l'IA vale tutto quanto già visto (ritmo
tra le mosse, animazioni, suono).

**Semplificazioni note:** non è modellato il tiro iniziale «un dado a testa» (comincia X);
non è imposta la regola del «dado maggiore obbligatorio» quando solo uno è giocabile;
niente cubo del raddoppio né punteggi gammon/backgammon. L'IA gioca *greedy* dado per dado
(l'expectiminimax è in TODO).

## Forza 4

**Giocatori:** 2. **Tavoliere:** griglia verticale 7 colonne × 6 righe.
**Obiettivo:** allineare quattro proprie pedine consecutive.

### Regole
- A turno si fa cadere una pedina in una colonna; occupa la posizione libera più in basso.
- Vince chi allinea **quattro** pedine consecutive in orizzontale, verticale o diagonale.
- Se la griglia si riempie senza allineamenti, la partita è **patta**.

### Come giocarci nell'app
Dal menu **Gioca** scegli **Forza 4** e imposta i due lati (umano o IA). Il tavoliere è
quello classico: **blu con i fori**, dischi **rossi** (X, marchiati ✕) e **gialli** (O,
marchiati ◯) — i marchi incisi distinguono i lati anche a chi non percepisce i colori.
Per muovere, clicca una casella qualsiasi della colonna oppure usa i pulsanti **▼** in
alto; passando sulla colonna (o mettendoci il fuoco da tastiera) il foro d'atterraggio
mostra l'**anteprima** del disco. Le colonne sono **numerate 1-7** sotto il tavoliere,
come nel log delle mosse. L'ultima mossa porta un anello chiaro e, a partita
conclusa, la **quaterna vincente** pulsa (ferma se il sistema chiede di ridurre il
movimento). Le caselle sono bottoni veri: **frecce** per esplorare la griglia, Invio per
giocare, etichette lette dallo screen reader («riga 5, colonna 4, pedina rossa»). La
pedina cade nella posizione libera più in basso. Contro l'IA la mossa avversaria compare
con un breve ritardo e animazione (il disco *cade* nella colonna). L'IA di Forza 4 usa
il provider remoto attivo (Qwen/Claude/OpenAI) se
configurato, altrimenti il **motore dedicato**: ricerca iterativa su bitboard nel budget di
tempo, che vede sempre vittorie e blocchi immediati e non concede mai una quaterna per
sbadataggine; i livelli del motore locale ne modulano tempo di riflessione e imprecisione.

---

## Othello

**Giocatori:** 2. **Tavoliere:** 8×8 (panno verde). **Obiettivo:** avere più pedine
del proprio colore a fine partita.

### Regole
- Il **Nero muove per primo**. Si parte con quattro pedine al centro (due per colore,
  in diagonale).
- Una mossa posa una pedina su una casella vuota che **imprigiona** almeno una fila
  contigua di pedine avversarie fra la pedina posata e una propria: le pedine
  imprigionate **si girano** e cambiano colore (valgono tutte le direzioni, diagonali
  comprese).
- Se un giocatore non ha mosse legali **passa automaticamente** (il turno resta
  all'avversario); quando nessuno dei due può muovere la partita finisce.
- Vince chi ha **più pedine**; stesso numero = patta.

### Come giocarci nell'app
Dal menu **Gioca** scegli **Othello** e imposta i due lati (umano o IA). Il lato X è
il **Nero** (dischi neri), il lato O il Bianco. Le caselle giocabili portano un
**puntino chiaro**: le altre caselle vuote sono disabilitate (non ogni casella gira
qualcosa). Il contatore delle pedine (`● n — ○ m`) è sempre visibile sopra il
tavoliere; il passo dell'avversario è automatico e non richiede nulla. Il tavoliere ha
le **coordinate a1-h8** (righe numerate dall'alto) come nel log delle mosse; lo screen
reader legge «d3, pedina nera» e le frecce esplorano tutta la griglia. L'IA usa il
provider remoto attivo se configurato, altrimenti il minimax locale con euristica
posizionale (angoli, mobilità).

---

## Gomoku

**Giocatori:** 2. **Tavoliere:** goban 15×15. **Obiettivo:** allineare cinque pietre.

### Regole
- Il **Nero muove per primo**. A turno si posa una pietra su un'intersezione libera
  (le pietre non si muovono né si catturano).
- Vince chi allinea **cinque o più** pietre consecutive in orizzontale, verticale o
  diagonale (variante *freestyle*: anche la fila da sei — overline — vale).
- Goban pieno senza cinquine = **patta**.

### Come giocarci nell'app
Dal menu **Gioca** scegli **Gomoku** e imposta i due lati. Il lato X è il **Nero**
(pietre nere), il lato O il Bianco. Si gioca cliccando l'intersezione (o con la
tastiera: frecce e Invio, come tutti i giochi); il goban ha le **coordinate a1-o15**
(righe numerate dall'alto) come nel log delle mosse. Contro l'IA risponde il **motore
dedicato**: ricerca sui candidati vicini alle pietre con tattica esatta (cinquina
immediata, blocco forzato, doppie minacce), oppure il provider remoto se configurato.

---

## Filetto 3D

**Giocatori:** 2 (X e O). **Tavoliere:** cubo di 4 livelli 4×4 (64 celle).
**Obiettivo:** occupare per primo una delle **76 linee** di quattro celle del cubo.

### Regole
- **X muove per primo**. A turno si posa il proprio simbolo in una cella libera di
  **qualunque livello**: non c'è gravità, le pedine non cadono.
- Le linee vincenti sono 76: le righe e le colonne di ogni livello, i **pilastri**
  verticali (la stessa cella sui quattro livelli), le diagonali di ogni piano
  (orizzontale o verticale) e le **4 diagonali del cubo** da angolo ad angolo.
- Cubo pieno senza linee = **patta**. Con gioco perfetto vince chi inizia (il gioco è
  risolto), ma trovare la strada è tutt'altro che banale.

### Come giocarci nell'app
Dal menu **Gioca** scegli **Filetto 3D** e imposta i due lati. Le celle si chiamano
come nel log delle mosse: **L2:b3** = livello 2, colonna b, riga 3 (righe numerate
dall'alto, L1 è il livello più basso).

- **Vista 3D** (predefinita): il cubo è disegnato come quattro lastre di vetro
  sovrapposte. **Trascina** per ruotarlo, **rotella** o **due dita** per lo zoom,
  **clic** su una cella per giocare; passando col puntatore vedi in trasparenza dove
  finirà la pedina. X è una croce bianca, O un anello dorato (forme diverse, non solo
  colori); l'anello azzurro segna l'ultima mossa, un'asta luminosa la linea vincente.
- **Vista a piani**: il pulsante **🧊 Vista 3D** la alterna con la vista 3D (la scelta
  resta memorizzata nel browser). I quattro livelli sono affiancati come quadranti di un
  8×8 — L1 in alto a sinistra, L2 a destra, L3 e L4 sotto — ciascuno con la sua tinta e
  l'etichetta nell'angolo. Se il browser non supporta WebGL c'è solo questa vista.
- **Tastiera** (in entrambe le viste): frecce per muoversi, **PagSu/PagGiù** per
  passare alla stessa cella del livello sopra o sotto, Invio per giocare. Nella vista
  3D la cella col fuoco è cerchiata d'oro; gli screen reader leggono «livello 2, b3».

Contro l'IA risponde il **motore dedicato** (tattica delle minacce: linea in una,
blocco forzato, forchette, con le sequenze forzate lette fino in fondo), oppure il
provider remoto se configurato. Spettatori, replay ed export GIF usano la vista a
piani (la GIF divide i quattro livelli come i quadranti dell'app).

---

## Modello per nuovi giochi

Per documentare un nuovo gioco, copiare questo schema:

```markdown
## <Nome del gioco>

**Giocatori:** 2. **Tavoliere:** <dimensioni/forma>.
**Obiettivo:** <condizione di vittoria>.

### Disposizione iniziale
<come si parte>

### Regole di movimento / azioni
<mosse ammesse>

### Mosse speciali / casi particolari
<se presenti — incl. eventuali nodi del caso/dadi>

### Fine della partita
<vittoria / sconfitta / patta>
```
