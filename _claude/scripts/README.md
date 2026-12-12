# build_index.py

Script che crea gli indici compatti del materiale ufficiale in `x_Mechanics/CLI/`. Gli indici finiscono in `x_Mechanics/_index/` e servono a Claude per cercare mostri, incantesimi, oggetti e altro senza leggere la cartella `CLI/`, che pesa circa 2 GB.

## Cosa fa

Per ogni sottocartella di `x_Mechanics/CLI/` crea un file con lo stesso nome in `x_Mechanics/_index/`:

| Cartella CLI | Indice | Colonne |
|---|---|---|
| `bestiary/` | `bestiary.md` | Slug, Nome, GS, Tipo, Ambiente, Fonte, Alias, Percorso |
| `spells/` | `spells.md` | Slug, Nome, Livello, Scuola, Classi, Fonte, Alias, Percorso |
| `items/` | `items.md` | Slug, Nome, Rarità, Categoria, Fonte, Alias, Percorso |
| altre (es. `races/`, `adventures/`) | stesso nome | Slug, Nome, Fonte, Tag, Alias, Percorso |

Ogni riga contiene lo slug, che serve per il link nelle note: `[[slug|Nome]]`, per esempio `[[misty-step-xphb|Misty Step]]`.

Lo script:
- salta le pagine di indice generate dal convertitore (classe `json5e-index` o titolo "Index of …");
- salta le cartelle senza note `.md`;
- sovrascrive gli indici esistenti a ogni esecuzione.

Non richiede librerie esterne: serve solo Python 3.

## Come si esegue

Dalla radice del vault, in PowerShell:

```powershell
python _claude\scripts\build_index.py
```

Senza argomenti lo script trova il vault da solo, perché sta in `_claude\scripts\`. Si può anche passare la radice del vault come argomento:

```powershell
python _claude\scripts\build_index.py "C:\Users\tomma\Documents\Storm King's Thunder - Claude"
```

Se la cartella `x_Mechanics\CLI` non esiste, lo script si ferma con il messaggio `Cartella CLI non trovata`. In quel caso controlla di essere nella radice giusta del vault.

## Quando eseguirlo

- la prima volta, dopo aver copiato `CLI/` nel vault;
- ogni volta che `x_Mechanics/CLI/` cambia, cioè dopo un nuovo export da 5e.tools o TTRPG-Convert-CLI;
- se Claude segnala che una voce ufficiale non si trova nell'indice.

Non serve eseguirlo dopo modifiche alle note di gioco, alle schede o ai bestiary personalizzati.

## Cosa non fare

- Non modificare gli indici a mano: vengono sovrascritti alla prossima esecuzione.
- Non committare `x_Mechanics/_index/`: è già esclusa da git in `.gitignore`.
- Non spostare `CLI/` dentro altre cartelle senza aggiornare `CLI_DIR` nello script.

## Dopo l'esecuzione

Lo script stampa una riga per indice, con il numero di voci. Per esempio:

```
x_Mechanics/_index/bestiary.md: 3200 voci
```

Se una cartella è saltata, lo script lo dice: `nessuna nota .md, saltata`.
