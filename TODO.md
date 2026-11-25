# TODO — Idee di potenziamento e miglioramento

> Backlog vivo del progetto: idee raccolte durante lo sviluppo, in ordine sparso dentro
> ogni categoria. Quando un punto viene realizzato, spostarlo in [ASIS.md](./ASIS.md)
> e documentarlo in [HANDOFF.md](./HANDOFF.md). Le voci con ⭐ sono quelle a maggior
> impatto percepito.

## Giochi

- [ ] Backgammon: affinamenti — tiro iniziale "un dado a testa", regola del dado
  maggiore obbligatorio, cubo del raddoppio, punteggi gammon/backgammon, IA
  expectiminimax (oggi greedy dado per dado).
- [ ] **Ludo** (nodi del caso, come il backgammon).

## Frontend / UX

- [ ] **Vista 3D — seguiti** (il Filetto 3D è FATTO, v. ASIS.md; l'impianto —
  strato visivo che rispecchia la griglia via `omniboard:board` — è riusabile):
  vista 3D anche nella pagina **spettatore/replay** (`watch.html` oggi mostra i
  quadranti); **vista 3D facoltativa per scacchi e dama** (pezzi per rivoluzione di
  un profilo, cavallo modellato a parte); nel Filetto 3D, **isolare un livello**
  per cliccare con precisione da angolazioni strette.
- [ ] **Compressione dei file statici in produzione** (gzip/brotli: WhiteNoise o
  reverse proxy) — three.js vendorizzato pesa ~2,1 MB grezzi, ~420 KB compressi; il
  pacchetto npm non ha più build minificate.
- [ ] **Lingue oltre l'inglese** — l'infrastruttura è a dizionario unico
  (`catalog_en.py` + `lessons/catalog_en.py`): una terza lingua richiede di
  evolvere `i18n.py` (oggi it/en) e un catalogo nuovo per lingua.

## Sicurezza / DevOps

- [ ] **WebSocket** al posto del polling — il candidato infrastrutturale più
  maturo (2026-07-11): oggi il polling regge mosse a distanza, presenza,
  campanella delle notifiche, dirette degli spettatori e tabelloni dei tornei;
  un canale unico li sostituirebbe tutti.
- [ ] **Rate limiting** sulle API pubbliche; configurazione **CORS** esplicita.
- [ ] **Audit log** delle operazioni super admin.
- [ ] **Docker Compose** (backend + frontend + PostgreSQL) per sviluppo e deploy.
- [ ] **Multi-processo / produzione**: PostgreSQL mai provato (le migrazioni Alembic
  sono pronte); coda delle mosse IA su Postgres `SKIP LOCKED` o Redis/RQ dietro la
  stessa interfaccia di `jobqueue.py`; `TOKENS_KEY` fissa nel `.env` (oggi la chiave
  si deriva da `ADMIN_TOKEN`); circuit breaker e pronostici del watch party vivono in
  memoria di processo — a più worker servirebbe Redis o simile.

## Statistiche avanzate del giocatore (idee da chess.com «Insights», 2026-07-07)

> Fonte studiata: chess.com/it/news/view/annuncio-statistiche-avanzate (funzione
> premium «Diamond»; da noi sarebbe GRATIS). Materia prima già in casa: analisi in
> cache (`analysis_json`), badge di qualità per mossa (`moves_json.quality`),
> `profile["accuracy"]`, `tc_category` sulle sessioni. Più partite analizzate =
> insights più ricchi (sinergia col pulsante «Analizza lo storico»). Le voci
> realizzate (pagina Statistiche, mosse geniali, cadenze, quattro aspetti,
> sottocategorie tattiche, pari fascia) sono in [ASIS.md](./ASIS.md).

- [ ] **Punteggio aggregato per categoria con peso alla recency**: le partite recenti
  contano più delle vecchie (decadimento esponenziale), come i rating.
- [ ] **Retro-etichettatura 💎**: le partite analizzate PRIMA del badge «sacrificio
  geniale» non hanno diamanti — serve un re-scan batch dei badge sulle analisi in cache.

## Visione — coaching, community e creator (idee del 2026-07-06, con valutazione)

> Sei proposte analizzate e ordinate per rapporto valore/sforzo. Prima le **primitive
> trasversali** che le sbloccano quasi tutte: costruite quelle, il resto è assemblaggio.
> Le primitive già realizzate (sistema puzzle, rating Elo) e l'AI Coach completo
> (spiegami la mossa, tilt, bias cognitivi) sono in [ASIS.md](./ASIS.md).

### Primitive mancanti (prerequisiti condivisi)

- [ ] **Presenza spettatori per partita** (chi sta guardando la sessione N; riusa
  l'infrastruttura heartbeat della community) — serve a: watch party, heatmap, OBS.

### 2. Repertoire dinamico e «Gatekeeper»

- [ ] Statistiche per variante già nel profilo (rendimento per apertura): esporre il
  «tracciatore di debolezze» con soglie e trend.
- [ ] **Gatekeeper**: puzzle mirati sulla linea debole come prerequisito per usarla in
  partita classificata. Dipende da: sistema puzzle + Elo. ⚠️ Design: **opt-in**
  («modalità allenatore severo»), mai default — lo studio come punizione allontana
  proprio i principianti.

### 3. Social & Community 2.0

- [ ] **Guerre tra clan / mappa dei territori**: punti influenza da vittorie/puzzle,
  territori in tempo reale. ⚠️ Richiede massa critica (con pochi utenti = territori
  vuoti percepiti come piattaforma morta); ruoli e inviti nei gruppi ci sono già
  (v. ASIS.md).
  Rimandare finché la community non è viva.
- [ ] **Mentorship marketplace** (sessioni 15′ con lavagna e voce): il pezzo più
  costoso della lista — WebRTC, scheduling, valuta. Ultimo della fila.

### 4. Watch party e spettatori

- [ ] **Pronostici in valuta virtuale** («patta», «sacrificio entro 10 mosse», …) con
  classifica dei pronosticatori — la heatmap dei clic è FATTA (v. ASIS.md) e i
  gettoni sono pronti: manca il collegamento (posta, verdetto, classifica).
  ⚠️ Lessico: «pronostici», MAI «scommesse»; nessuna conversione in denaro.

### 5. User-Generated Content ⭐ (miglior rapporto valore/sforzo dopo il coach)

- [ ] **Editor di Puzzle Story no-code**: composizione di posizioni + mosse richieste
  con verifica; il PLAYER è il motore del tutorial esistente. Servono: persistenza su
  DB (le lezioni oggi sono codice), validazione (`validate_lesson` c'è già),
  pubblicazione + moderazione.
- [ ] **Ricompense creator**: badge speciale, visibilità in home, valuta virtuale
  (niente ad-revenue: non abbiamo pubblicità).

### 6. Integrazione streaming (Twitch/OBS)

- [ ] Primo passo riusabile: **API pubblica documentata** (serve comunque a widget e
  overlay).
- [ ] Overlay OBS con statistiche live; **modalità streamer-vs-chat** (voto della chat
  ogni N mosse). ⚠️ Dipende da API di terzi (Twitch OAuth/chat) e ha valore solo con
  streamer reali interessati: in fondo alla coda.

**Ordine consigliato:** Pronostici coi gettoni (seguito a corto raggio: heatmap e
wallet sono pronti) → Editor Puzzle Story (miglior valore/sforzo) → Clan wars → OBS
(Puzzle, AI Coach e Valuta virtuale sono fatti: v. ASIS.md).
