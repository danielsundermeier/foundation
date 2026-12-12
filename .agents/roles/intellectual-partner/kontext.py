"""Liefert eine kleine Auswahl aus dem Gesprächsgedächtnis als JSON."""
import argparse
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
BLOG = ROOT.parents[3] / "blog"


def words(value):
    text = unicodedata.normalize("NFD", value.casefold())
    return set(re.findall(r"\w+", "".join(c for c in text if not unicodedata.combining(c))))


def load(folder):
    nodes = {}
    for path in sorted(folder.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("id") != path.stem:
            raise ValueError(f"ID passt nicht zu {path}")
        nodes[path.stem] = data
    return nodes


def check(nodes, blog):
    if not nodes:
        raise ValueError("Keine Bausteine gefunden")
    for key, node in nodes.items():
        for field in ("stand", "herkunft", "begriffe", "verweise"):
            if not node.get(field):
                raise ValueError(f"{key}: {field} fehlt")
        for target, reason in node["verweise"].items():
            if target not in nodes or not reason:
                raise ValueError(f"{key}: ungültiger Verweis auf {target}")
        for name in node["blog"]:
            if Path(name).name != name or not (blog / name).is_file():
                raise ValueError(f"{key}: Quelle fehlt: {name}")


def select(nodes, query, limit):
    terms = words(query)
    scores = {}
    for key, node in nodes.items():
        tags = words(" ".join(node["begriffe"]))
        body = words(" ".join(node.get(f, "") for f in
                             ("daniel", "korrektur", "textspur", "deutung", "hypothese")))
        score = (words(key) == terms, len(tags & terms), len({t for t in body & terms if len(t) >= 6}))
        if any(score):
            scores[key] = score
    ranked = sorted(scores, key=scores.get, reverse=True)
    return [nodes[key] for key in ranked[:limit]]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*")
    parser.add_argument("--limit", type=int, default=1)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit muss positiv sein")
    nodes = load(ROOT / "gedaechtnis")
    if args.check:
        check(nodes, BLOG)
        print(f"{len(nodes)} Bausteine geprüft")
    else:
        result = select(nodes, " ".join(args.query), args.limit) if args.query else list(nodes)
        print(json.dumps(result, ensure_ascii=False, indent=2))
