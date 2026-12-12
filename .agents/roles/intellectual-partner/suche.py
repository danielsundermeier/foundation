"""Suche im datierten Blogbestand. Alle Suchstämme müssen im Artikel vorkommen."""
import argparse
from datetime import date
from pathlib import Path
import re
import unicodedata


def norm(text):
    return unicodedata.normalize("NFC", text).casefold()


def search(folder, terms, until):
    for path in sorted(folder.glob("20*.md")):
        match = re.match(r"(\d{4}-\d\d-) *(\d\d)", path.name)
        if not match or date.fromisoformat("".join(match.groups())) > until:
            continue
        raw = path.read_text(encoding="utf-8-sig")
        body = re.sub(r"\A---\n.*?\n---\n", "", raw, count=1, flags=re.S)
        lines = body.splitlines()
        hits = [set(t for t in terms if t in norm(line)) for line in lines]
        if not lines or set().union(*hits) != terms:
            continue
        best = max(range(len(lines)), key=lambda i: len(hits[i]))
        line = lines[best].strip()
        pos = min(norm(line).index(t) for t in hits[best])
        start = max(0, pos - 80)
        number = raw.count("\n") - body.count("\n") + best + 1
        yield len(hits[best]), path, number, line[start:start+270]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("begriffe", nargs="+")
    parser.add_argument("--bis", type=date.fromisoformat, default=date.today())
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    folder = Path(__file__).resolve().parents[4] / "blog"
    if not folder.is_dir():
        parser.error(f"Blog fehlt: {folder}")
    results = sorted(search(folder, {norm(t) for t in args.begriffe}, args.bis), reverse=True)
    print(f"{len(results)} Texte bis {args.bis}")
    for _, path, number, excerpt in results[:args.limit]:
        print(f"{path}:{number}  {excerpt}")
