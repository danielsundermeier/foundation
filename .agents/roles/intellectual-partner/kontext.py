"""Liefert eine kleine Auswahl aus dem Gesprächsgedächtnis als JSON."""
import argparse
import json
from pathlib import Path
import re

from archiv import norm

ROOT = Path(__file__).resolve().parent
BLOG = ROOT.parents[3] / "blog"


def words(value):
    return set(re.findall(r"\w+", norm(value)))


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
        model = blog.parent / "weltmodell" / "modell"
        for target, tags in node.get("modellbegriffe", {}).items():
            if target not in node.get("modell", []) or not tags or not set(tags) <= set(node["begriffe"]):
                raise ValueError(f"{key}: ungültige Modellbegriffe für {target}")
        if model.is_dir():
            for target in node.get("modell", []):
                if not (model / (target + ".json")).is_file():
                    raise ValueError(f"{key}: Modell fehlt: {target}")
        for name in node["blog"]:
            if Path(name).name != name or not (blog / name).is_file():
                raise ValueError(f"{key}: Quelle fehlt: {name}")


def select(nodes, query, limit):
    terms = words(query)
    scores = {}
    for key, node in nodes.items():
        tags = words(" ".join(node["begriffe"]))
        body = words(" ".join(value for field, value in node.items()
                             if isinstance(value, str) and field not in {"id", "stand", "herkunft"}))
        score = (words(key) == terms, len(tags & terms),
                 bool(tags & terms and node.get("korrektur")),
                 len({t for t in body & terms if len(t) >= 6}))
        if any(score):
            scores[key] = score
    ranked = sorted(scores, key=scores.get, reverse=True)
    return [nodes[key] for key in ranked[:limit]]


def model_key(node, terms):
    return next((target for target, tags in node.get("modellbegriffe", {}).items()
                if terms & words(" ".join(tags))), node["modell"][0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="*")
    parser.add_argument("--limit", type=int, default=1)
    parser.add_argument("--mit-modell", action="store_true", help="Passenden Modellbezug pro Treffer laden")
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
        if args.mit_modell and args.query:
            for node in result:
                if node.get("modell"):
                    terms = words(" ".join(args.query))
                    key = model_key(node, terms)
                    file = BLOG.parent / "weltmodell" / "modell" / (key + ".json")
                    if file.is_file():
                        node["modellkontext"] = json.loads(file.read_text(encoding="utf-8"))
                    else:
                        node["hinweis"] = f"Modell fehlt: {key}"
        print(json.dumps(result, ensure_ascii=False, indent=2))
