#!/usr/bin/env python3
"""Validate src/data/dss/restorations/<slug>.json.

    python3 scripts/dss/check-restorations.py <slug> [--source <hebrew-export.txt>]

Checks that every entry points at a real "[…]" gap in our translation, that
fields are valid, and (when --source is given) that no conjectural or
formulaic restoration reproduces an editor's bracketed restoration from the
Hebrew transcription. Restorations from the Bible or from another copy of the
same work are exempt: those words are ancient, not an editor's.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASES = {'bible', 'parallel', 'formula', 'conjecture'}
CONF = {'high', 'medium', 'low'}


def norm(s):
    s = re.sub(r'[^\u05d0-\u05ea]', '', s)
    return s.translate(str.maketrans('ךםןףץ', 'כמנפצ'))


def editorial_fills(path):
    fills = []
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        for m in re.finditer(r'\[([^\]]*)\]', line):
            n = norm(m.group(1))
            if len(n) >= 4:
                fills.append(n)
    return fills


def main():
    slug = sys.argv[1]
    src = sys.argv[sys.argv.index('--source') + 1] if '--source' in sys.argv else None
    chapters = json.loads((ROOT / f'src/data/ancient/translations/{slug}.json').read_text())
    if isinstance(chapters, dict):
        chapters = chapters.get('chapters', chapters)
    data = json.loads((ROOT / f'src/data/dss/restorations/{slug}.json').read_text())
    fills = editorial_fills(src) if src else []
    errors, n = [], 0
    for key, entries in data['gaps'].items():
        c, v = (int(x) for x in key.split(':'))
        try:
            verse = chapters[c - 1][v - 1]
        except (IndexError, TypeError):
            errors.append(f'{key}: no such verse'); continue
        gaps = verse.count('[…]')
        seen = set()
        for e in entries:
            n += 1
            g = e.get('gap')
            if not isinstance(g, int) or not 1 <= g <= gaps:
                errors.append(f'{key}: gap {g} but verse has {gaps} gaps')
            if g in seen:
                errors.append(f'{key}: gap {g} twice')
            seen.add(g)
            if e.get('basis') not in BASES: errors.append(f'{key}: bad basis {e.get("basis")}')
            if e.get('confidence') not in CONF: errors.append(f'{key}: bad confidence')
            if not e.get('en', '').strip(): errors.append(f'{key}: empty en')
            if not e.get('he', '').strip(): errors.append(f'{key}: empty he')
            if e.get('basis') in ('bible', 'parallel') and not e.get('ref'): errors.append(f'{key}: {e["basis"]} needs ref')
            if '[' in e.get('en', '') or ']' in e.get('en', ''): errors.append(f'{key}: brackets in en')
            if fills and e.get('basis') in ('formula', 'conjecture'):
                h = norm(e.get('he', ''))
                if len(h) >= 8 and any(h in f for f in fills):
                    errors.append(f'{key} gap {g}: conjecture matches an editorial restoration: {e["he"]}')
    for err in errors:
        print('ERROR', err)
    print(f'{slug}: {n} restorations, {len(errors)} errors')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
