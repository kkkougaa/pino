#!/usr/bin/env python3
"""Sound effects for pino.html, cut from free CC0 packs (see SOURCES.md).
   build.py cut <packs_dir>   cut every recipe entry from the unpacked packs into assets/sfx/<key>_<n>.mp3
   build.py embed             put assets/sfx/*.mp3 into pino.html as the `const SFX_PACK=` line
   The game falls back to its synthesised sounds for any key that is missing from SFX_PACK."""
import sys, os, re, glob, subprocess, base64, tempfile, wave
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from recipe import R

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
OUT = os.path.join(ROOT, 'assets/sfx'); GAME = os.path.join(ROOT, 'pino.html'); SR = 44100

def find(packs, name):
    hits = sorted(p for p in glob.glob(os.path.join(packs, '**', name), recursive=True) if not os.path.basename(p).startswith('._'))
    if not hits: raise SystemExit('missing source file: ' + name)
    return hits[0]

def load(path, start, dur):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(start), '-i', path] + (['-t', str(dur)] if dur else []) + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.float32).copy()
    pk = np.abs(x).max() + 1e-9
    on = np.where(np.abs(x) > pk * 0.03)[0]
    a = max(0, on[0] - int(0.003 * SR)); b = min(len(x), on[-1] + int(0.02 * SR))
    x = x[a:b]
    f = min(len(x), int((0.04 if dur else 0.012) * SR)); x[-f:] *= np.linspace(1, 0, f) ** 2
    return x / pk

def variant(packs, layers):
    parts = []
    for ly in layers:
        src, st, du, g = ly[:4]; dl = ly[4] if len(ly) > 4 else 0
        parts.append((int(dl * SR), load(find(packs, src), st, du) * 10 ** (g / 20)))
    n = max(o + len(p) for o, p in parts); mix = np.zeros(n, np.float32)
    for o, p in parts: mix[o:o + len(p)] += p
    # loudest layer sets the level: the first layer's gain is the variant's gain
    return mix / (np.abs(mix).max() + 1e-9) * 10 ** ((parts and layers[0][3]) / 20) * 0.891

def cut(packs):
    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, '*.mp3')): os.remove(f)
    for key, vs in R.items():
        for i, layers in enumerate(vs):
            x = variant(packs, layers)
            with tempfile.TemporaryDirectory() as d:
                t = os.path.join(d, 'a.wav'); w = wave.open(t, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
                w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
                subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', t, '-b:a', '64k', os.path.join(OUT, '%s_%d.mp3' % (key, i))], check=True)
    print('cut %d sounds into %s' % (sum(len(v) for v in R.values()), OUT))

def embed():
    files = sorted(glob.glob(os.path.join(OUT, '*.mp3')))
    pack = {}
    for f in files:
        k, n = re.match(r'(.+)_(\d+)\.mp3$', os.path.basename(f)).groups()
        pack.setdefault(k, {})[int(n)] = "'data:audio/mpeg;base64,%s'" % base64.b64encode(open(f, 'rb').read()).decode()
    line = 'const SFX_PACK={%s};' % ','.join('%s:[%s]' % (k, ','.join(v[i] for i in sorted(v))) for k, v in sorted(pack.items()))
    html = open(GAME, encoding='utf-8').read()
    re_line = re.compile(r'^const SFX_PACK=.*$', re.M)
    if not re_line.search(html): raise SystemExit('pino.html has no "const SFX_PACK=" line to replace')
    html = re_line.sub(lambda m: line, html, count=1)
    open(GAME, 'w', encoding='utf-8').write(html)
    print('embedded %d sounds (%d keys) into pino.html (%d KB)' % (len(files), len(pack), len(line) // 1024))

if __name__ == '__main__':
    if sys.argv[1:2] == ['cut']: cut(sys.argv[2])
    elif sys.argv[1:2] == ['embed']: embed()
    else: print(__doc__)
