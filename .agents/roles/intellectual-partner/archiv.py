"""Liest die Textbestände direkt aus Git. Kein Cache mit Rohdaten."""
import argparse
from collections import Counter
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile
import unicodedata

ROOT = Path(__file__).resolve().parents[4]
SOURCES = {
    'blog': ['*.md', 'tweets'], 'x': ['published', 'posts', 'threads'],
    'd15r': ['resources/markdown', 'resources/tweets'],
    'knowledge': ['*.md'],
}


def norm(s):
    return unicodedata.normalize("NFC", s.casefold()).translate(
        str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "é": "e"}))


def extract(name, raw):
    if name.endswith('.json'):
        data = json.loads(raw)
        posts = data['posts'] if isinstance(data, dict) else data
        return '\n'.join(post['message'] for post in posts)
    return re.sub(r'\A---\r?\n.*?\n---[ \t]*\r?\n', '', raw, count=1, flags=re.S)


def corpus(base):
    for repo, paths in SOURCES.items():
        if not (base / repo / '.git').exists():
            import sys
            print(f"Quelle fehlt: {repo}", file=sys.stderr)
            continue
        cmd = ['git', '-C', str(base / repo), 'archive', 'HEAD', '--', *paths]
        with tarfile.open(fileobj=io.BytesIO(subprocess.check_output(cmd))) as tar:
            for entry in tar:
                name = entry.name
                if not entry.isfile() or not name.endswith(('.md', '.json')):
                    continue
                if name.startswith('.') or Path(name).name in ('AGENTS.md','README.md','schema.json'):
                    continue
                raw = tar.extractfile(entry).read().decode('utf-8-sig')
                yield repo + '/' + name, extract(name, raw)


def group(path):
    if re.match('blog/20', path):
        return 'blog/artikel'
    return '/'.join(path.split('/')[:(3 if path.startswith('d15r/') else 2)])


def find(docs, query, limit=6):
    terms = {norm(t) for t in query}
    results = []
    for path, body in docs:
        text = norm(body)
        if not all(t in text for t in terms):
            continue
        lines = [s for s in body.splitlines() if s.strip()]
        def relevance(line):
            n = norm(line)
            return sum(t in n for t in terms), not line.startswith('#')
        line = max(lines, key=relevance)
        n = norm(line)
        start = max(0, min((n.index(t) for t in terms if t in n), default=0)-90)
        score = (relevance(line)[0], sum(t in norm(Path(path).stem) for t in terms),
                 sum(min(5, text.count(t)) for t in terms))
        results.append((score, path, line[start:start+300]))
    return sorted(results, reverse=True)[:limit]


def topics(docs, terms):
    """Wortstämme liefern Suchspuren, keine Aussagen über Daniel."""
    patterns = {key: re.compile(r"\b(?:" + norm(pattern) + ")") for key, pattern in terms.items()}
    for path, body in docs:
        text = norm(body)
        title = norm(Path(path).stem)
        counts = {key: len(rx.findall(text)) + 4 * bool(rx.search(title))
                  for key, rx in patterns.items()}
        yield path, Counter({k:v for k,v in counts.items() if v})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('begriffe', nargs='*')
    parser.add_argument('--quelle', default='', help='Pfadanfang, z.B. blog/2022')
    parser.add_argument('--limit', type=int, default=6)
    parser.add_argument("--karte", action="store_true", help="Alle Dateien und stärkste Suchspuren als JSONL")
    parser.add_argument("--thema", help="Modell-ID, z.B. beziehung")
    args = parser.parse_args()
    docs = ((p, s) for p, s in corpus(ROOT) if p.startswith(args.quelle))
    if args.karte or args.thema:
        tags = json.loads(Path(__file__).with_name("spuren.json").read_text(encoding="utf-8"))
        if args.thema and args.thema not in tags:
            parser.error("Unbekanntes Thema")
        if args.thema:
            scores = dict(topics(docs, {args.thema: tags[args.thema]}))
            paths = [p for p in scores if scores[p]]
            chosen = sorted(paths, key=lambda p: scores[p][args.thema], reverse=True)
            for path in chosen[:args.limit]:
                print(path)
            raise SystemExit
        for path, scores in topics(docs, tags):
            print(json.dumps({"pfad": path, "spuren": dict(scores.most_common(3))}, ensure_ascii=False))
    elif args.begriffe:
        for _, name, line in find(docs, args.begriffe, args.limit):
            print(name, line, sep='\n  ')
    else:
        counts = Counter()
        for path, body in docs:
            counts[group(path)] += 1
        for key in sorted(counts):
            print(key, counts[key])
