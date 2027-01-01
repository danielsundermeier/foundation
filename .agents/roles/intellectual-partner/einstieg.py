"""Lokaler Gesprächseinstieg und paarweiser Vergleich mit der bisherigen Suche."""
import argparse
from collections import Counter
import json
import sys

from kontext import BLOG, ROOT, load, model_key, select, words


def rank(nodes, message, previous=""):
    """Einzelne IDs und neue Themen bleiben auch nach langen Beiträgen auffindbar."""
    current = [v["id"] for v in select(nodes, message, 3)]
    if not previous or words(message) in [words(k) for k in nodes]:
        return current
    combined = [v["id"] for v in select(nodes, previous + " " + message, 3)]
    if not current:
        return combined
    # Bei einer gezielten neuen Anfrage den alten Kontext nicht vorziehen.
    tags = nodes[current[0]]["begriffe"]
    if any(words(tag) == words(message) for tag in tags):
        return current
    return list(dict.fromkeys(combined[:1] + current[:1] + combined[1:] + current[1:]))


def decisions(nodes, message, previous=""):
    """Auslöser im aktuellen Beitrag, Kontext aus beiden Beiträgen."""
    now = words(message)
    # Nur kurze Anschlussfragen erben Auslöser aus dem vorherigen Kontext.
    both = now | words(previous) if len(now) <= 12 else now
    for key, node in nodes.items():
        for rule in node.get("entscheidungen", []):
            if (now & words(rule["signal"]) and
                    all(both & words(group) for group in rule["kontext"])):
                yield {"id": key, "stand": rule["stand"], "herkunft": node["herkunft"],
                       "folgerung": rule["folgerung"], "pruefung": rule["pruefung"]}


def context(nodes, message, previous="", limit=3):
    ranked = rank(nodes, message, previous)
    current = {v["id"] for v in select(nodes, message, len(nodes))}
    result = []
    for key in ranked[:limit]:
        node = nodes[key]
        source = message if key in current else previous
        tags = words(" ".join(node["begriffe"]))
        item = {"id": key, "begriffe": sorted(tags & words(source)),
                "bezug": "aktuell" if key in current else "Verlauf", "stand": node["stand"],
                "herkunft": node["herkunft"]}
        for field in ("daniel", "korrektur", "umsetzung", "modellwechsel", "textspur",
                      "deutung", "hypothese"):
            if node.get(field):
                item[field] = node[field]
        if node.get("modell"):
            target = model_key(node, words(source))
            path = BLOG.parent / "weltmodell" / "modell" / (target + ".json")
            if path.is_file():
                model = json.loads(path.read_text())
                item["modell"] = {k: model[k] for k in ("id", "position", "deutung")
                                  if k in model}
            else:
                item["hinweis"] = "Modell fehlt: " + target
        item["quellen"] = sorted(node["blog"], key=lambda name:
            -len(words(name) & words(source)))[:3]
        item["verweise"] = node["verweise"]
        result.append(item)
    return {"bezug": "Treffer prüfen" if result else "Archiv prüfen",
            "entscheidungen": list(decisions(nodes, message, previous)), "kontext": result}


def compare(nodes, cases):
    counts = Counter()
    for i, case in enumerate(cases, 1):
        q, p, expected = case["aktuell"], case.get("vorher", ""), case["ziel"]
        if expected not in nodes:
            raise ValueError(f"Unbekanntes Ziel in Fall {i}")
        for label, keys in [("alt", [v["id"] for v in select(nodes, q, 3)]),
                            ("alt_mit_verlauf", [v["id"] for v in select(nodes, p + " " + q, 3)]),
                            ("neu", rank(nodes, q, p))]:
            for n in (1, 3):
                counts[f"{label}_{n}"] += int(expected in keys[:n])
        counts["faelle"] += 1
    return dict(counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vergleich", action="store_true", help="JSON-Zeilen von stdin")
    parser.add_argument("--dialog", action="store_true", help="JSON mit aktuell und vorher von stdin")
    args = parser.parse_args()
    nodes = load(ROOT / "gedaechtnis")
    if args.vergleich:
        output = compare(nodes, (json.loads(line) for line in sys.stdin if line.strip()))
    else:
        data = json.load(sys.stdin) if args.dialog else {"aktuell": sys.stdin.read()}
        output = context(nodes, data["aktuell"], data.get("vorher", ""))
    print(json.dumps(output, ensure_ascii=False, indent=2))
