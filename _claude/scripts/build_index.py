#!/usr/bin/env python3
"""Genera gli indici compatti di x_Mechanics/CLI/ per il vault D&D.

Uso:
    python build_index.py [RADICE_VAULT]

Senza argomento usa la cartella che contiene _claude/ (questo script sta in
_claude/scripts/). Per OGNI sottocartella di x_Mechanics/CLI/ crea un indice
con lo stesso nome nella cartella x_Mechanics/_index/:

    CLI/bestiary/  ->  _index/bestiary.md
    CLI/spells/    ->  _index/spells.md
    CLI/items/     ->  _index/items.md
    CLI/races/     ->  _index/races.md      (e cosi' via per tutte le cartelle)

Per bestiary, spells e items le colonne sono specifiche (GS, livello, rarita'...).
Per le altre cartelle le colonne sono generiche (fonte e tag).

Usa solo la libreria standard di Python 3 (nessuna installazione richiesta).
Rieseguibile in qualsiasi momento: sovrascrive gli indici esistenti.
"""
import re
import sys
from datetime import date
from pathlib import Path

CLI_DIR = Path("x_Mechanics") / "CLI"
INDEX_DIR = Path("x_Mechanics") / "_index"
TAG_PREFIX = "ttrpg-cli/"
# Pagine di indice generate dal convertitore: non sono voci del compendio.
# Attenzione: "json5e-note" e' la classe di TUTTE le pagine (anche le voci),
# quindi qui si usa solo "json5e-index", che e' specifica delle pagine indice.
SKIP_CSS = {"json5e-index"}
MAX_TAG = 6       # tag generici mostrati per voce
MAX_ALIAS = 3     # alias mostrati per voce


def _unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def as_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def parse_frontmatter(text):
    """Legge un frontmatter YAML semplice (chiavi scalari e liste a blocchi).

    Restituisce (dati, corpo). Se non c'e' frontmatter, restituisce ({}, testo).
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, text

    data, key = {}, None
    for line in lines[1:end]:
        if not line.strip():
            continue
        item = re.match(r"^\s*-\s+(.*)$", line)
        if item and key is not None:
            if isinstance(data.get(key), list):
                data[key].append(_unquote(item.group(1)))
            continue
        kv = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if kv:
            key = kv.group(1)
            value = kv.group(2).strip()
            data[key] = [] if value == "" else _unquote(value)
    return data, "\n".join(lines[end + 1:])


def tag_values(tags, path):
    """Valori dei tag ttrpg-cli/<path>/...

    Esempio: tag_values(tags, "monster/cr") con il tag
    "ttrpg-cli/monster/cr/5" restituisce ["5"].
    """
    prefix = f"{TAG_PREFIX}{path}/"
    return [t[len(prefix):] for t in tags if t.startswith(prefix)]


def first(values, default="—"):
    return values[0] if values else default


def fonte_of(tags):
    """Sigla della fonte, es. 'xphb' da 'ttrpg-cli/compendium/src/5e/xphb'."""
    values = tag_values(tags, "compendium/src")
    return values[0].split("/")[-1] if values else "—"


def generic_tags(tags):
    """Tag generici (escluso compendium/) in forma abbreviata."""
    altri = [
        t[len(TAG_PREFIX):] for t in tags
        if t.startswith(TAG_PREFIX) and not t.startswith(TAG_PREFIX + "compendium/")
    ]
    testo = "; ".join(altri[:MAX_TAG])
    if len(altri) > MAX_TAG:
        testo += f" (+{len(altri) - MAX_TAG})"
    return testo or "—"


def heading_name(body, fallback):
    """Primo titolo '# ...' del corpo. Toglie un eventuale link markdown."""
    for line in body.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            link = re.match(r"^\[(.+)\]\(.*\)$", title)
            return link.group(1) if link else title
    return fallback


# --- colonne specifiche per le cartelle piu' usate ---------------------------

def monster_fields(tags, body):
    return [
        first(tag_values(tags, "monster/cr")),
        first(tag_values(tags, "monster/type")),
        ", ".join(tag_values(tags, "monster/environment")) or "—",
        fonte_of(tags),
    ]


def spell_fields(tags, body):
    return [
        first(tag_values(tags, "spell/level")),
        first(tag_values(tags, "spell/school")),
        ", ".join(tag_values(tags, "spell/class")) or "—",
        fonte_of(tags),
    ]


def item_fields(tags, body):
    categoria = [
        t for t in tag_values(tags, "item")
        if not t.startswith(("age/", "rarity/"))
    ]
    return [
        first(tag_values(tags, "item/rarity")),
        first(categoria),
        fonte_of(tags),
    ]


def generic_fields(tags, body):
    return [fonte_of(tags), generic_tags(tags)]


SPECIFIC = {
    "bestiary": (["GS", "Tipo", "Ambiente", "Fonte"], monster_fields),
    "spells": (["Livello", "Scuola", "Classi", "Fonte"], spell_fields),
    "items": (["Rarità", "Categoria", "Fonte"], item_fields),
}
GENERIC = (["Fonte", "Tag"], generic_fields)


# --- raccolta e scrittura -----------------------------------------------------

def build_rows(folder, root, campi):
    rows = []
    for md in sorted(folder.rglob("*.md")):
        text = md.read_text(encoding="utf-8", errors="replace")
        fm, body = parse_frontmatter(text)
        # Salta le pagine di indice (es. spells/spells.md, giant/giant.md).
        if SKIP_CSS & set(as_list(fm.get("cssclasses"))):
            continue
        if md.stem == md.parent.name:
            continue
        nome = heading_name(body, md.stem)
        # Sicurezza: le pagine indice hanno come titolo "Index of ...".
        if nome.startswith("Index of"):
            continue
        tags = as_list(fm.get("tags"))
        rows.append({
            "slug": md.stem,
            "nome": nome,
            "campi": campi(tags, body),
            "alias": [a for a in as_list(fm.get("aliases")) if a],
            "percorso": md.relative_to(root).as_posix(),
        })
    return rows


def cell(value):
    text = str(value).replace("|", "/").replace("\n", " ").strip()
    return text or "—"


def alias_text(aliases, nome):
    altri = [a for a in aliases if a.casefold() != nome.casefold()]
    if not altri:
        return "—"
    testo = "; ".join(altri[:MAX_ALIAS])
    if len(altri) > MAX_ALIAS:
        testo += f" (+{len(altri) - MAX_ALIAS})"
    return testo


def render(cartella, colonne, rows):
    intestazione = ["Slug", "Nome", *colonne, "Alias", "Percorso"]
    linee = [
        f"# Indice {cartella}",
        "",
        f"> Generato da `_claude/scripts/build_index.py` il {date.today().isoformat()} "
        f"({len(rows)} voci). Non modificare a mano: rigenerare dopo ogni "
        "aggiornamento di `x_Mechanics/CLI/`.",
        "> Per linkare una voce nelle note usare `[[slug|Nome]]`.",
        "",
        "| " + " | ".join(intestazione) + " |",
        "|" + "---|" * len(intestazione),
    ]
    for r in rows:
        valori = [
            r["slug"], r["nome"], *r["campi"],
            alias_text(r["alias"], r["nome"]), r["percorso"],
        ]
        linee.append("| " + " | ".join(cell(v) for v in valori) + " |")
    return "\n".join(linee) + "\n"


def main(argv):
    if len(argv) > 1:
        root = Path(argv[1]).resolve()
    else:
        # Questo file sta in <vault>/_claude/scripts/ -> la radice e' parents[2].
        root = Path(__file__).resolve().parents[2]

    cli = root / CLI_DIR
    if not cli.is_dir():
        sys.exit(f"Cartella CLI non trovata: {cli}")

    out_dir = root / INDEX_DIR
    out_dir.mkdir(parents=True, exist_ok=True)

    for folder in sorted(p for p in cli.iterdir() if p.is_dir()):
        colonne, campi = SPECIFIC.get(folder.name, GENERIC)
        rows = build_rows(folder, root, campi)
        if not rows:
            print(f"{folder.name}: nessuna nota .md, saltata")
            continue
        rows.sort(key=lambda r: (r["nome"].casefold(), r["slug"]))
        destinazione = out_dir / f"{folder.name}.md"
        with open(destinazione, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(render(folder.name, colonne, rows))
        print(f"{destinazione.relative_to(root).as_posix()}: {len(rows)} voci")


if __name__ == "__main__":
    main(sys.argv)
