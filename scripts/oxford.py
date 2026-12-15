"""Check candidate headwords against the American Oxford 3000 lookup index."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = '2026-12-15'
LEVELS = ('A1', 'A2', 'B1', 'B2')


def normalize(word):
    return ' '.join(word.lower().replace('’', "'").split())


def digest(word):
    return hashlib.sha256(word.encode()).hexdigest()[:24]


class Oxford:
    def __init__(self, root):
        data = json.loads((root / 'vocabulary/oxford3000.json').read_text())
        self.forms = data['forms']
        self.levels = {key: level for level in LEVELS for key in data[level]}
        if len(self.levels) != data['headwords']:
            raise ValueError('Oxford index count mismatch')

    def base(self, word):
        word = normalize(word)
        return self.forms.get(word, word)

    def level(self, word):
        return self.levels.get(digest(self.base(word)))

    def check(self, candidates, words, known, date):
        previous = {self.base(w['word']) for w in words if w['dateAdded'] < date}
        previous.update(self.base(w) for w in known)
        bases = [self.base(w) for w in candidates]
        errors = []
        if len(set(bases)) != 3 or previous.intersection(bases):
            errors.append('Use three distinct new headwords, excluding known and prior words')
        levels = [self.level(w) for w in candidates]
        if sum(bool(l) for l in levels) < 2 or not {'A1', 'A2'}.intersection(levels):
            errors.append('Require two Oxford headwords including at least one A1/A2')
        return errors


if __name__ == '__main__':
    ox = Oxford(ROOT)
    folder = ROOT / 'vocabulary'
    words = json.loads((folder / 'learning.json').read_text())['words']
    known = json.loads((folder / 'known.json').read_text())['words']
    used = {ox.base(w['word']) for w in words} | {ox.base(w) for w in known}
    for word in sys.argv[1:]:
        print(word, ox.base(word), ox.level(word) or '情境字', '已收錄' if ox.base(word) in used else '可選')
    dates = sorted({w['dateAdded'] for w in words if w['dateAdded'] >= START})[-30:]
    recent = [w['word'] for w in words if w['dateAdded'] in dates]
    print(f'新制最近 {len(dates)} 篇：Oxford {sum(bool(ox.level(w)) for w in recent)}/{len(recent)}，目標 80%')
