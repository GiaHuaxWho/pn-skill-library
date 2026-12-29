"""Phần chung: đọc dữ liệu dự án, dựng lớp nền 1080x1920 30 fps có hòa cảnh.

Thư mục này được chép vào <dự án>/work/. Mọi đường dẫn trong work/du_lieu.json tính từ gốc dự án.
"""
from functools import lru_cache
from pathlib import Path
import json, os, subprocess as sp, sys
import cv2 as cv, numpy as np

os.chdir(Path(__file__).resolve().parents[1])
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
cv.setNumThreads(4)
W, H, F = 1080, 1920, 30


def load(file):
    return json.loads(Path(file).read_text(encoding='utf-8-sig'))


def dump(file, data):
    Path(file).parent.mkdir(parents=True, exist_ok=True)
    Path(file).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf8')


for folder in ('work', 'qc', 'output'):
    Path(folder).mkdir(exist_ok=True)
DL = load('work/du_lieu.json')
words = load('voice/words.json')                       # [{"text", "start", "end"}, ...]
N = round((words[-1]['end'] + DL.get('duoi_giay', 1.0)) * F)
D = N / F
out, thumb = 'output/final.mp4', 'output/thumbnail.png'
base_path, mix_path = 'work/nen.mp4', 'work/mix.m4a'
shots = DL['nen']


def ease(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


@lru_cache(None)
def encoder(q):
    """Dùng GPU NVIDIA nếu chạy được, không thì libx264."""
    nv = ['-c:v', 'h264_nvenc', '-preset', 'p5', '-rc', 'vbr', '-cq', str(q), '-b:v', '0']
    test = sp.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=s=256x256:d=0.1', *nv, '-f', 'null', '-'],
                  capture_output=True)
    return nv if test.returncode == 0 else ['-c:v', 'libx264', '-preset', 'medium', '-crf', str(q)]


def writer(path, q, extra=()):
    return sp.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
                     '-s', f'{W}x{H}', '-r', str(F), '-i', '-', *extra,
                     '-vf', 'scale=out_color_matrix=bt709,format=yuv420p', *encoder(q), '-g', '60',
                     '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                     '-movflags', '+faststart', path], stdin=sp.PIPE)


def span(i):
    """Khung đầu, khung cuối của cảnh nền i, tính cả nửa đoạn hòa cảnh."""
    r = shots[i].get('hoa', 0)
    start = max(0, round((shots[i]['tu'] - r) * F))
    end = round((shots[i + 1]['tu'] + shots[i + 1].get('hoa', 0)) * F) if i + 1 < len(shots) else N
    return start, end


def check_shots():
    assert shots[0]['tu'] == 0, 'Cảnh nền đầu tiên phải bắt đầu từ giây 0'
    for i, s in enumerate(shots):
        assert Path(s['file']).exists(), f"Thiếu footage: {s['file']}"
        dur = float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                     '-of', 'csv=p=0', s['file']]))
        a, b = span(i)
        speed = (s['ra'] - s['vao']) * F / (b - a)
        assert s['ra'] <= dur + .05, f"Cảnh nền {i + 1}: giây ra {s['ra']} vượt độ dài nguồn {dur:.2f}"
        note = '' if .8 <= speed <= 1.5 else '   <- ngoài 0,8-1,5 lần, nên đổi đoạn nguồn'
        print(f"Nền {i + 1}: {a / F:6.2f}-{b / F:6.2f} s, tốc độ {speed:.2f}{note}", flush=True)


def source(i):
    s = shots[i]
    start, end = span(i)
    dur = (end - start) / F
    speed = (s['ra'] - s['vao']) / dur
    smooth = f'minterpolate=fps={F}:mi_mode=mci:mc_mode=aobmc:vsbmc=1' if s.get('noi_suy') else f'fps={F}'
    cache = f'work/nen_{i + 1:02d}.mp4'
    sp.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(s['vao']), '-t', str(s['ra'] - s['vao']), '-i', s['file'],
            '-an', '-vf', f'scale=-2:1080:flags=lanczos,setpts=(PTS-STARTPTS)/{speed},{smooth},'
            'tpad=stop_mode=clone:stop_duration=0.3', '-t', str(dur), *encoder(12), '-pix_fmt', 'yuv420p', cache], check=True)
    cap = cv.VideoCapture(cache)
    x0, x1 = s.get('tam_x', [.5, .5])
    z0, z1 = s.get('zoom', [1.02, 1.10])
    lut = np.clip((np.arange(256)[:, None] - 10) * np.array([.93, .99, 1.05]) * s.get('sang', .68) + np.array([6, 7, 9]),
                  0, 255).astype('uint8').reshape(256, 1, 3)
    frame = None
    for n in range(start, end):
        ok, im = cap.read()
        if ok:
            frame = im
        assert frame is not None, s['file']
        h, w = frame.shape[:2]
        u = (n - start) / (end - start)
        k = min(h / H, w / W) / (z0 + (z1 - z0) * u)     # luôn lấp đầy khung, không lộ viền
        cx = np.clip((x0 + (x1 - x0) * u) * w, W * k / 2, w - W * k / 2)
        m = np.float32([[k, 0, cx - W * k / 2], [0, k, (h - H * k) / 2]])
        fr = cv.warpAffine(frame, m, (W, H), flags=cv.WARP_INVERSE_MAP | cv.INTER_LINEAR, borderMode=cv.BORDER_REPLICATE)
        yield cv.LUT(fr, lut)
    cap.release()


def backgrounds():
    check_shots()
    enc = writer(base_path, 14)
    y, x = np.ogrid[-1:1:H * 1j, -1:1:W * 1j]
    mask = np.clip(1 - .24 * x * x - .63 * y * y - .19 * np.clip((y - .38) / .27, 0, 1), .17, 1)
    mask = cv.merge([np.uint8(mask * 255)] * 3)
    ranges = [span(i) for i in range(len(shots))]
    streams = {}
    for n in range(N):
        imgs = []
        for i, (a, b) in enumerate(ranges):
            if a <= n < b:
                if i not in streams:
                    streams[i] = source(i)
                imgs.append((i, next(streams[i])))
                if n == b - 1:
                    streams.pop(i).close()
        assert imgs, f'Không có cảnh nền ở giây {n / F:.2f}'
        fr = imgs[0][1]
        if len(imgs) > 1:
            i, im = imgs[-1]
            u = ease((n - ranges[i][0]) / (2 * shots[i]['hoa'] * F))
            fr = cv.addWeighted(fr, 1 - u, im, u, 0)
        enc.stdin.write(cv.multiply(fr, mask, scale=1 / 255).tobytes())
    enc.stdin.close()
    assert enc.wait() == 0
