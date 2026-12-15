"""Optional index rebuild: python3 scripts/import_oxford.py /path/to/official.pdf (PyMuPDF 1.28.2)."""
import hashlib
import json
import re
import sys
from pathlib import Path

import pymupdf

from oxford import LEVELS, ROOT, digest, normalize

SOURCE = 'https://www.oxfordlearnersdictionaries.com/external/pdf/wordlists/oxford-3000-5000/American_Oxford_3000_by_CEFR_level.pdf'
SHA = '393971c674d7eba72b40a77c84bc0b7b350dd4241b26154cfe30d0720f9d303e'


def build(pdf):
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != SHA:
        raise ValueError('Source changed. Review layout before rebuilding.')
    entries = {}
    level = None
    with pymupdf.open(pdf) as pages:
        for page in pages:
            for line in page.get_text().splitlines():
                line = ' '.join(line.split())
                if line in LEVELS:
                    level = line
                    continue
                if not level or not line or not line[0].isalpha() or line.startswith('The Oxford'):
                    continue
                if line in ('adj.', 'number'):  # wrapped POS labels
                    continue
                word = re.split(r' (?:\(|n\.|v\.?$|v\.|adj\.|adv\.|prep\.|det\.|pron\.|conj\.|exclam\.|number|modal|auxiliary|noun\.|indefinite|definite)', line)[0]
                word = normalize(re.sub(r'[12™]$', '', word.split(',')[0]))
                entries.setdefault(word, level)
    if len(entries) != 2980:
        raise ValueError("Unexpected headword count")
    forms = dict(pair.split('/') for pair in (
        'hours/hour stairs/stair printed/print listed/list saved/save locked/lock folded/fold '
        'boarding/board affected/affect cancelled/cancel canceled/cancel larger/large damaged/damage '
        'expired/expire stuck/stick allowed/allow delayed/delay directions/direction reserved/reserve '
        'chipped/chip iced/ice striped/stripe sandals/sandal blocked/block pedestrians/pedestrian'
    ).split())
    data = dict(source=SOURCE, sha256=SHA, headwords=len(entries), forms=forms)
    for level in LEVELS:
        data[level] = sorted(digest(w) for w, value in entries.items() if value == level)
    print(len(entries), [len(data[l]) for l in LEVELS], [w for w in entries if ' ' in w])
    (ROOT / 'vocabulary/oxford3000.json').write_text(json.dumps(data, indent=2) + '\n')


if __name__ == '__main__':
    build(Path(sys.argv[1]))
