"""Đếm số khung khác nhau trong từng giây, để tìm cảnh giật vì lặp khung.

python work/count_flow.py output/final.mp4 [thêm file...]
Giây nào dưới 29 khung khác nhau là có lặp khung (trừ chỗ đứng yên có chủ ý).
"""
import subprocess
import sys

if len(sys.argv) < 2:
    sys.exit(__doc__)
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
for path in sys.argv[1:]:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:v:0', '-vf', 'scale=270:-2', '-f', 'framemd5', '-'],
                         capture_output=True, text=True, check=True).stdout
    hashes = [l.split(',')[-1].strip() for l in raw.splitlines() if l and not l.startswith('#')]
    counts = [len(set(hashes[i:i + 30])) for i in range(0, len(hashes) - 29, 30)]
    slow = [f'giây {i}: {c}' for i, c in enumerate(counts) if c < 29]
    print(f"{path}: {len(hashes)} khung. " + ('Lặp khung ở ' + ', '.join(slow) if slow else 'Không giây nào lặp khung.'))
