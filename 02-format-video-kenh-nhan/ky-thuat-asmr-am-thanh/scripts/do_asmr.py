"""Đo lớp tiếng động ASMR trên MP4 cuối: câm / ổn / ồn.

python do_asmr.py <final.mp4> [--voice voice.mp3] [--fx work/fx.wav] [--ref <mp4 mẫu>] [--json]
--fx: lớp tiếng động riêng (wav/npy, xuất trước khi cộng giọng/nhạc) để đo ĐỘ ĐỀU.
Exit 0 = PASS/WARN, 1 = FAIL. Ngưỡng: SKILL.md mục 5.
"""
import sys, json, argparse, subprocess as sp
import numpy as np

R = 48000
WIN = R // 10  # 100 ms

# (câm FAIL dưới, vùng ổn thấp, vùng ổn cao, ồn FAIL trên)
# Hiệu chỉnh trên 4 bản: bản được khen / bản bị chê câm / bản bị chê ồn / bản bị chê không đều.
GAP_VOICE = (-35.0, -33.0, -27.0, -24.0)  # khoảng lặng = lúc giọng < −45 dBFS. Khen −30,5; câm −38,9; ồn −20,4
GAP_PCT = (-31.0, -29.0, -23.0, -21.0)    # khi không có --voice: 30% cửa sổ nhỏ nhất. Khen −25,3; câm −32,5; ồn −19,5
HI = (None, -37.0, -30.0, -28.0)


def load(path):
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'])
    x = np.frombuffer(raw, '<f4').astype(float)
    n = len(x) // WIN * WIN
    return x[:n].reshape(-1, WIN)


def rms_db(f):
    return 20 * np.log10(np.sqrt((f ** 2).mean(1)) + 1e-9)


def measure(path, voice=None):
    f = load(path)
    rms = rms_db(f)
    spec = np.abs(np.fft.rfft(f * np.hanning(WIN), axis=1)) ** 2
    fr = np.fft.rfftfreq(WIN, 1 / R)
    hi = 10 * np.log10(spec[:, fr > 5000].sum(1) / (spec.sum(1) + 1e-12) + 1e-12)
    if voice:
        v = rms_db(load(voice))
        quiet = np.zeros(len(rms), bool)
        quiet[:len(v)] = v[:len(rms)] < -45
        quiet[len(v):] = True  # đuôi sau lời
        how = 'giọng < −45 dBFS'
    else:
        quiet = rms < np.percentile(rms, 30)
        how = '30% cửa sổ nhỏ nhất'
    if quiet.sum() < 5:
        quiet = rms < np.percentile(rms, 30)
        how = '30% cửa sổ nhỏ nhất (giọng gần như liên tục)'
    crest = 20 * np.log10(np.abs(f).max(1) / (np.sqrt((f ** 2).mean(1)) + 1e-9))
    loud_gaps = sorted(((float(rms[i]), float(i) / 10) for i in np.where(quiet)[0]), reverse=True)[:5]
    return {
        'file': path, 'gap_db': float(np.median(rms[quiet])), 'hi_db': float(np.median(hi)),
        'gap_hi_db': float(np.median(hi[quiet])), 'crest_db': float(np.median(crest)),
        'gap_mode': how, 'loudest_gaps_s': [round(t, 1) for _, t in loud_gaps],
    }


def evenness(path, tail_from=None):
    """Độ đều của bus fx theo cửa sổ 0,5 s: khoảng im tuyệt đối và độ chênh giữa các đoạn."""
    if path.endswith('.npy'):
        x = np.load(path).astype(float)
        x = x.mean(1) if x.ndim > 1 else x
    else:
        raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'])
        x = np.frombuffer(raw, '<f4').astype(float)
    h = R // 2
    n = len(x) // h
    lv = np.array([20 * np.log10(np.sqrt(np.mean(x[i * h:(i + 1) * h] ** 2)) + 1e-12) for i in range(n)])
    dead = lv < -55
    runs, start = [], None
    for i, d in enumerate(list(dead) + [False]):
        if d and start is None: start = i
        if not d and start is not None:
            if i - start >= 4: runs.append((start * .5, i * .5))  # ≥ 2 s im (bản được khen có 1 chỗ 1,5 s)
            start = None
    alive = lv[~dead]
    med = float(np.median(alive)) if len(alive) else -120.0
    spread = float(np.percentile(alive, 90) - np.percentile(alive, 10)) if len(alive) > 4 else 0.0
    # 'To' = vượt trung vị +10 dB (có nền tiếng phòng thì nhát gõ thường cao hơn trung vị 6–9 dB, vẫn đúng)
    loud = [round(float(i) * .5, 1) for i in np.where(lv > med + 10)[0]]
    return {'fx_median_db': med, 'fx_spread_p90_p10_db': spread, 'dead_runs_s': runs,
            'dead_share': float(dead.mean()), 'loud_s': loud, 'timeline_db': [round(float(v), 1) for v in lv]}


def judge_even(e):
    notes, verdict = [], 'PASS'
    # Bản được khen: im 13%, chênh 11,5 dB. Bản bị chê "chỗ ồn chỗ tĩnh": im 57%, khối im 2,5–7 s.
    long_runs = [r for r in e['dead_runs_s'] if r[1] - r[0] >= 3]
    if long_runs or e['dead_share'] > .30:
        verdict = 'FAIL'
    elif e['dead_runs_s']:
        verdict = 'WARN'
    if e['dead_runs_s']:
        runs = ', '.join(f'{a:.1f}–{b:.1f}s' for a, b in e['dead_runs_s'])
        notes.append(f"im tuyệt đối {e['dead_share']*100:.0f}% thời lượng; tắt hẳn ≥ 2 s ở {runs} (bật/tắt từng khối nghe loạn)")
    if e['fx_spread_p90_p10_db'] > 15:
        verdict = 'FAIL'; notes.append(f"chênh mức giữa các đoạn {e['fx_spread_p90_p10_db']:.1f} dB > 15")
    elif e['fx_spread_p90_p10_db'] > 12 and verdict != 'FAIL':
        verdict = 'WARN'; notes.append(f"chênh mức giữa các đoạn {e['fx_spread_p90_p10_db']:.1f} dB > 12")
    if len(e['loud_s']) > 2 and verdict != 'FAIL':
        verdict = 'WARN'; notes.append(f"đoạn to vượt trung vị +10 dB ở giây {e['loud_s']}")
    return verdict, notes


def judge(m):
    GAP = GAP_VOICE if m['gap_mode'].startswith('giọng') else GAP_PCT
    notes, verdict = [], 'PASS'
    g, h = m['gap_db'], m['hi_db']
    if g < GAP[0]:
        verdict = 'FAIL'; notes.append(f'khoảng lặng {g:.1f} dB < {GAP[0]}: gần như câm, thiếu tiếng thao tác')
    elif g > GAP[3]:
        verdict = 'FAIL'; notes.append(f'khoảng lặng {g:.1f} dB > {GAP[3]}: nền tiếng động quá dày/ồn')
    elif not GAP[1] <= g <= GAP[2]:
        verdict = 'WARN'; notes.append(f'khoảng lặng {g:.1f} dB ngoài vùng ổn {GAP[1]}…{GAP[2]}')
    if h > HI[3]:
        verdict = 'FAIL'; notes.append(f'cao tần {h:.1f} dB > {HI[3]}: tiếng xì (thường do nền nhiễu tự tạo)')
    elif not HI[1] <= h <= HI[2] and verdict != 'FAIL':
        verdict = 'WARN'; notes.append(f'cao tần {h:.1f} dB ngoài vùng ổn {HI[1]}…{HI[2]}')
    return verdict, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video')
    ap.add_argument('--voice')
    ap.add_argument('--ref')
    ap.add_argument('--fx')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    m = measure(a.video, a.voice)
    verdict, notes = judge(m)
    ref = measure(a.ref) if a.ref else None
    even = None
    if a.fx:
        even = evenness(a.fx)
        v2, n2 = judge_even(even)
        notes += n2
        order = ['PASS', 'WARN', 'FAIL']
        verdict = max(verdict, v2, key=order.index)
    if a.json:
        print(json.dumps({'verdict': verdict, 'notes': notes, 'video': m, 'ref': ref, 'evenness': even}, ensure_ascii=False, indent=2))
    else:
        rows = [('video', m)] + ([('mẫu', ref)] if ref else [])
        print(f"{'':6s} {'khoảng lặng':>12s} {'>5kHz':>8s} {'>5kHz lặng':>11s} {'crest':>6s}")
        for name, x in rows:
            print(f"{name:6s} {x['gap_db']:12.1f} {x['hi_db']:8.1f} {x['gap_hi_db']:11.1f} {x['crest_db']:6.1f}")
        print(f"khoảng lặng tính theo: {m['gap_mode']}; to nhất ở giây {m['loudest_gaps_s']}")
        if even:
            print(f"bus fx: trung vị {even['fx_median_db']:.1f} dBFS, chênh p90–p10 {even['fx_spread_p90_p10_db']:.1f} dB, im tuyệt đối {even['dead_share']*100:.0f}% thời lượng")
        print(verdict + (': ' + '; '.join(notes) if notes else ''))
    sys.exit(1 if verdict == 'FAIL' else 0)


if __name__ == '__main__':
    main()
