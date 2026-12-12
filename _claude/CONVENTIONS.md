# CONVENTIONS — Vault "Storm King's Thunder - Claude"

Questo file descrive come è organizzato il vault della campagna e come Claude deve scrivere o modificare le note. Va letto all'inizio di ogni sessione di lavoro.

## 1. Lingua

- La prosa delle note è in **italiano**, per facilitarne la lettura al tavolo.
- Le etichette dei template (Population, Ruler, Name, Quote, Appearance, Roleplaying, Background, Key Info, ecc.) restano in inglese.
- Nomi di mostri, incantesimi, oggetti, luoghi e termini di gioco restano in inglese (es. *Initiative*, *Saving Throw*, *Eldritch Blast*), per facilitare la ricerca online per parola chiave.
- Per oggetti e luoghi con un nome italiano ufficiale o in uso, il nome italiano va nel campo `aliases` del frontmatter, così la ricerca funziona in entrambe le lingue.

## 2. Struttura del vault

| Cartella | Contenuto | Come si usa |
|---|---|---|
| `0. Scratch Notes/` | Appunti grezzi, bozze, materiale di partenza (es. `Storm King's Thunder.md`, `Alexandrian Notes/`, `Tables for Encounters.md`, `Sword Coast - Travel Map.md`, `Session Note (Lazy DM).md`, cioè la struttura di riferimento per le note di sessione, non un template) | Scrittura libera. Claude può leggere; spostare una nota qui di solito significa che è da rifinire. |
| `1. Party/` | Una sottocartella per personaggio giocante (Arvydas, Cahir, Draciar, Krieg Zamok, Lyra Belacqua, Persia) con nota principale `Nome.md`, più eventuali file accessori (scheda PDF, background, ritratto). Note generali: `Character lv 5 notes.md`, `Party's Magic Item.md`. | Schede e stato dei personaggi. Non modificare i PDF. |
| `2. Campaign Notes/` | `Session 0` … `Session 4`. Ogni sessione è una cartella con la nota principale `Session N.md` e le note di incontro `Session N - Encounter <Luogo>.md`. `Recap Previous Campaign.md` riassume la campagna precedente. | Il diario di gioco: cosa è successo, quando, con chi. |
| `3. World Notes/` | Il mondo. Sottocartelle: `Calendar and Event/` (calendario di Harptos), `Deity/`, `Locations/`, `Miscellaneous/`, `NPCs/`, `Organizations/`. | Enciclopedia del mondo. Ogni entità ha una nota propria, collegata con `[[ ]]`. |
| `4. Rules Notes/` | Regole della casa: `Homebrew Rules.md`, `Bladesinger.md`, `Important Rules and Tables.md`, `Special Facilities.md`. | Regole non ufficiali o riassunti usati al tavolo. |
| `x_Mechanics/` | `bestiary/`: statblock personalizzati (`*-custom.md`) nel formato del plugin statblock. `CLI/`: materiale ufficiale scaricato da 5e.tools. `_index/`: un indice per ogni cartella di `CLI/`, generato dallo script. | `bestiary/` è scrivibile su richiesta. **`CLI/` è di sola lettura** e va consultato tramite gli indici (vedi sezione 8). `_index/` si rigenera con lo script, non a mano. |
| `v_Riferimenti/` | Testi di riferimento per la trama: `SKT ufficiale/` (campagna ufficiale, 18 file in inglese, da `x_Mechanics/CLI/adventures/storm-kings-thunder/`) e `SKT remix/` (le 24 pagine di The Alexandrian con le modifiche alla campagna, numerate e rinominate). | **Sola lettura per Claude.** Si consulta per la trama, ma non è canone: la campagna può discostarsi (sezione 8b). |
| `y_Assets/` | Immagini (mappe, ritratti, immagini di luoghi) e file `.markers.json` accanto alle mappe interattive. | Solo riferimenti dalle note. Claude non modifica le immagini. |
| `w_Templates/` | Modelli di nota: `NPC Template.md`, `Insert City.md`, `Insert Scene.md`, `Insert Event.md`, `Insert Map.md`, `Insert Missed Event.md`, `Insert Monster.md`, `Insert Monster (Custom).md`, `Session Template.md`. | Da copiare per ogni nuova nota (sezione 7). |
| `z_ZoomMap/` | Cartella `SVGs/` usata dal plugin mappe interattive. | Non modificare. Esclusa da git. |
| `.obsidian/` | Configurazione di Obsidian e dei plugin (sezione 13). | Solo lettura per Claude. |
| `_claude/` | Questo file, altre istruzioni, lo script `scripts/build_index.py` con la sua guida `scripts/README.md`, e `template-tracking.md` (template da assegnare o correggere). | Escluso da Obsidian (`userIgnoreFilters`) e dalle ricerche di Claude sulle note di gioco. |

Regole di posizione:
- Una nota va nella cartella del suo tipo. Se un tipo non ha cartella, chiedere prima di crearla.
- Non creare nuove cartelle di primo livello senza conferma.

## 3. Nomi dei file

- **NPC e personaggi**: `Nome Cognome.md` (es. `Clementine Jones.md`, `Halla Stoneshaft.md`). Un solo nome se è l'unico conosciuto.
- **Luoghi**: `Nome.md`. Se un luogo sta dentro un altro, usare una sottocartella con il nome del luogo padre (`Locations/Leilon/House of Thalivar (Leilon).md`).
- **Disambiguazione**: se lo stesso nome esiste già (es. due locande), aggiungere il luogo tra parentesi: `Knight's Goblet Inn (Leilon).md`.
- **Sessioni**: `Session N.md`; incontri: `Session N - Encounter <Luogo>.md`.
- **Immagini e file accessori**: il ritratto va in `y_Assets/` con lo stesso nome della nota (`Cahir.jpg`), come per gli NPC. I file accessori di un'entità usano il nome della nota più un suffisso dopo ` - ` (es. `Cahir - Scheda.pdf`, `Cahir - Background.md`). I file già presenti con i prefissi `IMG-`, `BG-`, `Scheda-` restano come sono finché non si decide di rinominarli.
- **Nomi unici**: un nome di file deve essere unico nel vault, perché i link di Obsidian si risolvono per nome. Prima di creare una nota, verificare che non esista già una nota con lo stesso nome o un alias.
- Evitare i caratteri `: / ? * " < > |`.

## 4. Frontmatter

Le note esistenti usano il frontmatter YAML solo in parte. Quando si crea una nota nuova, usare questo blocco:

```yaml
---
aliases:
  - Nome alternativo
status: bozza                  # vedi valori sotto
template: NPC Template         # file in w_Templates/ usato per crearla
obsidianUIMode: preview        # solo per note con statblock
statblock: inline              # solo per note con statblock
---
```

- `aliases`: nomi con cui la nota viene cercata e collegata. Per oggetti e luoghi, aggiungere il nome italiano se esiste.
- `status`: stato di avanzamento della nota. Valori ammessi:
  - `segnaposto`: nota vuota o quasi, creata solo come bersaglio di un link. Da riempire o eliminare.
  - `bozza`: contenuto parziale o non ancora verificato con il tavolo.
  - `pronta`: completa e verificata, pronta per il tavolo.
- `template`: nome del template (senza estensione) da cui la nota è stata creata. Serve a Claude per verificare la coerenza e per individuare le note da aggiornare se il template cambia (sezione 7). Lasciare vuoto se la nota non nasce da un template.
- `obsidianUIMode` e `statblock` servono per i blocchi statblock; metterli solo nelle note che ne hanno uno.
- Le note esistenti senza `status` o `template` non vanno modificate per aggiungerli senza conferma.
- Non inventare altri campi. Se un valore non si conosce, lasciarlo vuoto.

## 5. Link (sintassi Obsidian)

| Scopo | Sintassi |
|---|---|
| Link a una nota | `[[Clementine Jones]]` |
| Link con testo diverso | `[[Clementine Jones\|Clit]]`, `[[Gristle Pete\|Gristle]]` |
| Link a una sezione | `[[Nota#Sezione]]` |
| Embed (mostra il contenuto) | `![[Clementine Jones.webp\|right lp\|200]]` (immagini) |
| Link a materiale ufficiale | `[[eldritch-blast-xphb\|Eldritch Blast]]` (slug dell'indice + nome visibile) |

Regole:
- Usare `[[...]]` per tutte le note del vault. Non usare link markdown per le note.
- Il link punta al nome del file, senza cartella e senza `.md`.
- **Non creare link a note inesistenti.** Se una nota non esiste, creare comunque il link solo dopo aver elencato i link mancanti alla fine della risposta, così l'utente può decidere se crearli.
- Linkare la prima menzione significativa di un'entità in ogni nota, non ogni occorrenza.
- Gli incantesimi e i mostri ufficiali si linkano con lo slug dell'indice (es. `[[misty-step-xphb|Misty Step]]`), non con il testo nudo.

## 6. Tag e marcatori

- Un contenuto incerto da controllare con il tavolo si segna con `status: bozza` nel frontmatter (sezione 4).
- Note in evidenza: callout di Obsidian (`> [!note]-`) per mappe e materiale secondario.
- Promemoria di sessione: le note di sessione usano evidenziazioni colorate all'inizio:
  - `==🔴 …==` per le TODO list urgenti da completare prima della prossima sessione;
  - `==🟠 …==` per i dettagli da definire;
  - `==🔵 …==` per le idee da approfondire.
  Claude può aggiungere o rimuovere questi promemoria solo su richiesta.

## 7. Template e struttura delle note

Per ogni nota nuova, partire dal template corrispondente in `w_Templates/`:

- **NPC** → `NPC Template.md`: Name, Quote (opzionale), Appearance (un dettaglio, non una descrizione completa), Roleplaying (un manierismo), Background (lo stretto necessario), Key Info (opzionale). Ritratto con `![[Nome.png|right lp|200]]`. Nelle note già esistenti lo schema può variare: rispettare la nota corrente.
- **Luogo** → `Insert City.md` (città/villaggio) o `Insert Map.md` (mappa): blocco `zoommap` con l'immagine in `y_Assets/`, poi **Population**, **Ruler**, **Notes**, e le liste `# NPCs:` e `# Locations:` con i link.
- **Sessione** → `Session Template.md`: Giocata il (data reale di gioco), Data (data in-world), Presenti, TODO con i promemoria 🔴🟠🔵, un'apertura da leggere al tavolo (sotto le 200 parole), Scene con Agenda, Bang, Location, NPCs e Information to share, un blocco *Incontro* dentro ogni scena con il link alla nota di incontro, poi Fine Sessione (Scoperte e indizi, Ganci per la prossima sessione) e Note del DM. Le note di sessione già scritte (Session 0–3) hanno una struttura più libera: si adeguano al template solo su richiesta.
- **Scena** → `Insert Scene.md`: Scene Title, Agenda, Bang, Location, Characters, End.
- **Incontro** → nota `Session N - Encounter <Luogo>.md` con i mostri linkati o con `Insert Monster.md` (statblock di un mostro ufficiale).
- **Mostro personalizzato** → `Insert Monster (Custom).md`: il file va salvato in `x_Mechanics/bestiary/` con nome `nome-custom.md`, e richiamato dalle note con `![[nome-custom]]`.
- **Evento / mappa** → `Insert Event.md`, `Insert Map.md`.

Regole:
- Non rimuovere sezioni del template. Se una sezione non serve, lasciarla con `—`.
- Mantenere i segnaposto `_..._` finché non vengono compilati.
- **Coerenza**: ogni nota del suo tipo deve seguire il template corrispondente. Claude controlla che le note nuove e quelle modificate ne rispettino la struttura e segnala le deviazioni.
- **Template mancante**: se per un tipo di nota non esiste un template in `w_Templates/`, Claude lo chiede prima di procedere e propone una bozza da approvare, invece di inventare una struttura.
- **Template modificato**: se un template cambia, Claude se ne accorge e chiede se applicare la modifica anche alle note create con la versione precedente (quelle con il campo `template` corrispondente). Non aggiorna le note esistenti senza risposta.

## 8. Materiale ufficiale (`x_Mechanics/CLI/`)

- Claude **non legge** `x_Mechanics/CLI/` in blocco: è molto grande (~2 GB).
- Gli indici sono in `x_Mechanics/_index/`, uno per ogni cartella di `CLI/`, con lo stesso nome (es. `bestiary.md`, `spells.md`, `items.md`, `races.md`). Ogni indice è una tabella con slug, nome, dati di gioco, alias e percorso del file. Claude li consulta per primi e poi apre solo il file necessario.
- Gli indici sono generati da `_claude/scripts/build_index.py` (Python 3, nessuna libreria esterna). Per rigenerarli, dalla radice del vault: `python _claude\scripts\build_index.py`. Rigenerare dopo ogni aggiornamento di `CLI/`. Non modificarli a mano.
- Il materiale CLI non si copia nelle note: si linka. Solo i mostri personalizzati vanno in `bestiary/`.
- Materiale nuovo da 5e.tools: chiedere conferma prima di aggiungerlo.

### 8b. Riferimenti di trama (`v_Riferimenti/`)

- `SKT ufficiale/` è la campagna *Storm King's Thunder* così come pubblicata: punto di partenza ("baseline"). Il file `storm-kings-thunder.md` è l'indice dei capitoli.
- `SKT remix/` contiene le modifiche di The Alexandrian alla campagna. Sono le versioni modificate: quando una scena o un personaggio della nostra campagna differisce dall'ufficiale, la causa è di solito lì.
- I file sono in inglese, come l'originale. Le note di gioco restano in italiano (sezione 1): quando si cita un passo ufficiale, si riassume in italiano e si linka il file.
- Nomi dei file del remix: `NN - Titolo.md`, dove `NN` è il numero originale della pagina (`01` … `24`). Il titolo è quello della pagina. Per la lista completa vedi `v_Riferimenti/SKT remix/`.
- Le immagini non sono copiate: i file ufficiali le richiamano da `x_Mechanics/CLI/adventures/storm-kings-thunder/img/`, quindi questa cartella deve esistere perché le immagini si vedano.
- Le pagine del remix sono conversioni grezze da HTML: contengono ancora intestazioni, loghi e sezioni di commento del sito. Non vanno ripulite senza richiesta.
- Claude usa questi file per la trama di riferimento e li cita con un link, senza ricopiarne il testo nelle note di gioco.

### 8c. Dati dei personaggi per bilanciare gli incontri

Quando si preparano incontri o si valuta la difficoltà di uno scontro, Claude legge i dati dei personaggi da queste fonti, in quest'ordine:

- **`1. Party/<Nome>/<Nome>.md`**: la scheda in tabelle (sezioni *Scheda*, *Caratteristiche*, *Abilità*, *Attacchi*, *Incantesimi*, *Tratti*). Per Arvydas, Cahir, Draciar, Krieg Zamok, Lyra Belacqua e Persia è la fonte principale. Le schede PDF (`Scheda-*.pdf`) sono l'originale e non si modificano.
- **`1. Party/Character lv 5 notes.md`** e **`1. Party/Party's Magic Item.md`**: livello comune del gruppo, oggetti magici e note generali.
- Se una scheda è incompleta (es. CA o PF vuoti), Claude lo segnala e non stima il valore.
- Raebrim, Rayleigh, Theralion e Anastrianna non sono personaggi giocanti attuali: non entrano nei calcoli di difficoltà.

Uso di questi dati:
- Claude può calcolare la difficoltà dell'incontro (budget di XP, moltiplicatore per numero di nemici) con i PF, la CA, i tiri salvezza e i danni della scheda.
- Le statistiche dei mostri vanno cercate in `x_Mechanics/_index/bestiary.md` o nei `bestiary/*-custom.md`. Se un mostro non è in questi file, Claude lo chiede prima di inventarne le statistiche (sezione 11).
- Per rendere lo scontro più interessante, Claude può proporre idee tattiche (terreno, obiettivi alternativi, rinforzi, minacce ambientali) legate ai punti di forza e debolezza dei personaggi. Sono proposte da approvare, non fatti di campagna: non si scrivono in una nota senza richiesta.
- Ogni giudizio sulla difficoltà è indicativo: il tavolo decide.

## 9. Modifiche e sicurezza

- **Non eliminare né sovrascrivere una nota senza conferma esplicita.**
- Prima di modifiche che toccano più di 5 file, elencare cosa si intende cambiare e attendere un sì.
- Non spostare o rinominare file senza dirlo: i link vanno aggiornati ovunque. Obsidian lo fa da solo quando si rinomina una nota nell'app (sezione 13); Claude deve farlo a mano sui file.
- Non modificare `y_Assets/`, `z_ZoomMap/`, `.obsidian/`, `.git/`, né `x_Mechanics/CLI/`.
- Le note di sessione (`2. Campaign Notes/`) sono la memoria della campagna: aggiungere, non riscrivere, a meno che non sia esplicitamente richiesto.

## 10. Stile

- Frasi brevi e leggibili a voce alta al tavolo.
- Descrizioni sensoriali in paragrafi; meccaniche di gioco in elenco puntato.
- Nomi propri con la maiuscola iniziale.
- Scrivere come una nota di gioco, non come un'enciclopedia.

## 11. Chiedere sempre prima di

- decidere in quale cartella collocare una nota non chiara;
- scrivere un fatto che contraddice una nota esistente (es. date, nomi, cronologia);
- inserire statistiche di gioco non presenti in `x_Mechanics/`;
- creare note per link che non esistono;
- creare un template nuovo o modificare un template esistente, e applicare una modifica di template alle note già scritte;
- aggiungere `status` o `template` a note esistenti che non li hanno;
- modificare `.gitignore` o la configurazione di Obsidian;
- applicare una regola ambigua o mancante in questo file.

## 12. Git

- Il vault è un repository git collegato a `https://github.com/TommyR06/SKT-campaign.git` (branch `main`, da `.git/config`).
- `.gitignore` esclude:
  - `CLI/` (materiale ufficiale, ~2 GB);
  - `z_ZoomMap/` (SVG del plugin mappe);
  - `x_Mechanics/_index/` (indici generati);
  - immagini (`*.png`, `*.jpg`, `*.jpeg`, `*.webp`, `*.gif`) e PDF (`*.pdf`);
  - i file di workspace e cache di Obsidian.
- `v_Riferimenti/` **non è ancora in `.gitignore`**. Il testo è copyrighted e non va pubblicato: serve una decisione dell'utente (vedi sezione 11) prima di aggiungerla a `.gitignore`. Finché non è decisa, i file risultano non tracciati nel repository.
- I file `.markers.json` delle mappe **restano nel repository**: sono piccoli e contengono i marker delle mappe interattive.
- Claude non esegue comandi git sul computer dell'utente: i commit e i push li fa l'utente dall'ambiente locale.

## 13. Configurazione Obsidian (sola lettura per Claude)

Letta da `.obsidian/`. Claude non la modifica.

- **Tema e stile**: tema `moonstone` con CSS "ITS Theme"; snippet attivi `dnd5e-compendium`, `align`, `callouts-dnd`.
- **Plugin community**:
  - `zoom-map`: mappe interattive con marker (`.markers.json`);
  - `obsidian-5e-statblocks`: statblock inline per mostri e PNG;
  - `obsidian-admonition`: callout personalizzati;
  - `table-editor-obsidian`: modifica delle tabelle;
  - `various-complements`, `advanced-cursors`, `obsidian-style-settings`: utilità di editing e stile.
- **Plugin core attivi**: esplora file, ricerca, grafo, backlink, canvas, proprietà, template (cartella `w_Templates`), bases, file-recovery, page-preview, sync.
- **Impostazioni rilevanti**:
  - `alwaysUpdateLinks: true`: quando si rinomina una nota nell'app, Obsidian aggiorna tutti i link. Per rinominare, usare l'app e non Claude.
  - `userIgnoreFilters: ["_claude/"]`: la cartella `_claude/` è nascosta a Obsidian.
  - `livePreview: false`: le note si aprono in modalità sorgente.
- **Scorciatoie**: `Alt+T` inserisce un template; `Alt+E` alterna anteprima e modifica.
- **Sync**: il plugin core `sync` è attivo. Con Obsidian Sync e git insieme, possono nascere conflitti: fare pull prima di lavorare con Claude e commit dopo.

## 14. Stato della campagna

Aggiornare questa sezione alla fine di ogni sessione.

- **Sessioni giocate:** Session 0 (festa di Highharvestide, 30 Eleint 1491 DR), Session 1 (2 Marpenoth), Session 2 (5 Marpenoth), Session 3 (5 Marpenoth, pomeriggio).
- **Session 4:** in preparazione. La data in-world è ancora da definire.
- **Prossimo evento dichiarato:** il primo Bastion Turn (promemoria 🔴 in Session 3).
- **Ultima scena di Session 3:** Avvicinandosi a Nightstone, verso Waterdeep.
- **Fili aperti dai promemoria:** dinamiche dell'incontro a Thornhold; Bastione (infermeria, tempio di Helm); i Lizardfolk che si fanno più aggressivi prima dell'inverno.
