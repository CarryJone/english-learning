"""Generate shared whole-sentence recordings for selected matrix IDs."""
import argparse
import asyncio
import itertools
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def combinations(item):
    columns = item['columns']
    for indices in itertools.product(*(range(1, len(c)) for c in columns)):
        name = ''.join(map(str, indices)) + '.mp3'
        yield name, ' '.join(c[i][0] for c, i in zip(columns, indices)) + item['end']


async def main():
    config = json.loads((ROOT / 'assets/voices.json').read_text())
    items = json.loads((ROOT / 'vocabulary/patterns.json').read_text())['items']
    patterns = {item['id']: item for item in items}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids', nargs='+', choices=patterns)
    parser.add_argument('--provider', choices=['edge', 'kokoro'], default=config['defaultProvider'])
    args = parser.parse_args()
    cfg = config['providers'][args.provider]
    voice = config['roles']['traveler'][cfg['voiceField']]
    if args.provider == 'kokoro':
        import soundfile
        from kokoro_onnx import Kokoro
        engine = Kokoro(str(ROOT / cfg['modelPath']), str(ROOT / cfg['voicesPath']))
    else:
        import edge_tts

    for pid in args.ids:
        target = ROOT / 'assets/matrix' / pid
        files = dict(combinations(patterns[pid]))
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in files.items():
                path = Path(tmp) / name
                if args.provider == 'kokoro':
                    samples, rate = engine.create(text, voice=voice, speed=cfg['speed'], lang=cfg['language'])
                    soundfile.write(path.with_suffix('.wav'), samples, rate)
                    subprocess.run(['ffmpeg', '-v', 'error', '-i', path.with_suffix('.wav'),
                                    '-b:a', '48k', path], check=True)
                else:
                    await edge_tts.Communicate(text, voice, rate=cfg['rate']).save(str(path))
                subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', path,
                                '-f', 'null', '-'], check=True)
                print(pid, name, text, flush=True)
            target.mkdir(parents=True, exist_ok=True)
            for name in files:
                (Path(tmp) / name).replace(target / name)
            manifest = dict(provider=args.provider, voice=voice, files=files)
            (target / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')


if __name__ == '__main__':
    asyncio.run(main())
