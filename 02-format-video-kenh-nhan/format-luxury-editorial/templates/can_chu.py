"""Ghép giờ từng từ của Whisper vào đúng lời đã duyệt.

whisper voice/voice.mp3 --model small --language vi --word_timestamps True --output_format json --output_dir voice
python work/can_chu.py voice/voice.json voice/loi_thoai_chot.txt voice/words.json

Chữ Whisper nghe sai được suy giờ từ các chữ đứng cạnh và in ra để bạn nghe lại.
"""
import difflib
import json
import re
import sys
from pathlib import Path

if len(sys.argv) != 4:
    sys.exit(__doc__)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
src, script, dst = map(Path, sys.argv[1:])
heard = [(p, w['start'], w['end']) for s in json.loads(src.read_text(encoding='utf-8-sig'))['segments']
         for w in s.get('words', []) for p in w['word'].split()]
if not heard:
    sys.exit('File Whisper không có giờ từng từ: chạy lại với --word_timestamps True')
text = script.read_text(encoding='utf-8-sig').split()


def key(w):
    return re.sub(r'[^\w]', '', w.lower())


times = [None] * len(text)
sm = difflib.SequenceMatcher(None, [key(w) for w in text], [key(h[0]) for h in heard], autojunk=False)
for a, b, n in sm.get_matching_blocks():
    for k in range(n):
        times[a + k] = heard[b + k][1:]
guess, i = [], 0
while i < len(text):
    if times[i]:
        i += 1
        continue
    j = i
    while j < len(text) and not times[j]:
        j += 1
    t0 = times[i - 1][1] if i else 0
    t1 = times[j][0] if j < len(text) else max(heard[-1][2], t0 + .25 * (j - i))
    t1 = max(t1, t0 + .02 * (j - i))
    total, at = sum(len(w) for w in text[i:j]), t0
    for k in range(i, j):
        step = (t1 - t0) * len(text[k]) / total
        times[k] = (at, at + step)
        at += step
        guess.append(f'{text[k]} ({times[k][0]:.2f}s)')
    i = j
dst.write_text(json.dumps([dict(text=w, start=round(t[0], 3), end=round(t[1], 3)) for w, t in zip(text, times)],
                          ensure_ascii=False, indent=1), encoding='utf8')
print(f'{len(text)} chữ, khớp {len(text) - len(guess)}. Ghi {dst}')
if guess:
    print('NGHE LẠI: ' + ', '.join(guess))
