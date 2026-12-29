"""Trộn giọng + nhạc nền (hệ câm): nhạc thấp hơn giọng 18-22 dB, tổng -12,5 LUFS, đỉnh <= -1,5 dBTP."""
from base import *
import re
R = 48000
L = round(R * D)


def decode(fn, offset=0, fx='anull', loop=False):
    raw = sp.check_output(['ffmpeg', '-loglevel', 'error', *(['-stream_loop', '-1'] if loop else []), '-ss', str(offset),
                           '-i', fn, '-t', str(D), '-vn', '-af', fx, '-ar', str(R), '-ac', '2', '-f', 'f32le', '-'])
    buf = np.frombuffer(raw, '<f4').reshape(-1, 2)
    return np.pad(buf, ((0, max(0, L - len(buf))), (0, 0)))[:L]


def rms(x):
    return float(10 * np.log10(np.mean(x * x) + 1e-14))


def meter(fn):
    r = sp.run(['ffmpeg', '-hide_banner', '-i', fn, '-vn', '-af', 'loudnorm=I=-12.5:TP=-1.7:LRA=7:print_format=json',
                '-f', 'null', '-'], capture_output=True)
    return json.loads(re.search(r'\{\s*"input_i".*?\}', r.stderr.decode(errors='replace'), re.S).group())


def mix():
    gap = DL.get('nhac_thap_hon_giong_db', 20)
    assert 18 <= gap <= 22, 'nhac_thap_hon_giong_db phải nằm trong 18-22'
    v = decode('voice/voice.mp3', 0, 'highpass=f=62,equalizer=f=7600:t=q:w=0.8:g=-1.6,'
               'acompressor=threshold=0.15:ratio=2.2:attack=6:release=95:knee=2.5')
    m = decode(DL['bgm'], DL.get('bgm_tu_giay', 0),
               'highpass=f=53,lowpass=f=10400,equalizer=f=1950:t=q:w=0.7:g=-2', loop=True)
    # Hạ nhạc nhẹ khi có lời: bộ dò 10 ms, hạ nhanh, hồi chậm
    flat = v.reshape(-1)
    level = (np.pad(flat, (0, -len(flat) % 960)).reshape(-1, 960) ** 2).mean(1) ** .5
    e, env = 0, []
    for a in level:
        target = min(1, a / .052)
        e += (target - e) * (.38 if target > e else .051)
        env.append(e)
    m = m * 10 ** (-np.interp(np.arange(L), np.arange(len(env)) * 480, env)[:, None] * 5.8 / 20)
    m[:9600] *= np.linspace(.2, 1, 9600)[:, None]
    m[-42240:] *= np.cos(np.linspace(0, np.pi / 2, 42240))[:, None] ** 1.3
    m *= 10 ** ((rms(v) - rms(m) - gap) / 20)
    x = v + m
    gain = -15.1 - rms(x)
    for _ in range(6):
        sp.run(['ffmpeg', '-loglevel', 'error', '-y', '-ar', str(R), '-ac', '2', '-f', 'f32le', '-i', '-', '-af',
                f'volume={gain}dB,aresample=192000,alimiter=limit=0.772:attack=5:release=70:level=false:latency=true,'
                f'aresample={R}', '-ar', str(R), '-c:a', 'aac', '-b:a', '256k', mix_path],
               input=x.astype('<f4').tobytes(), check=True)
        stats = meter(mix_path)
        err = -12.5 - float(stats['input_i'])
        if abs(err) < .1:
            break
        gain += err * 1.05
    print(f"Âm thanh: {stats['input_i']} LUFS, đỉnh {stats['input_tp']} dBTP, nhạc thấp hơn giọng {gap} dB", flush=True)
    dump('work/mix.json', dict(bgm=DL['bgm'], bgm_tu_giay=DL.get('bgm_tu_giay', 0), voice_rms=round(rms(v) + gain, 2),
                               music_rms=round(rms(m) + gain, 2), difference=round(rms(v) - rms(m), 2), aac=stats))
    assert abs(err) <= .5 and float(stats['input_tp']) <= -1.5, 'Âm thanh ngoài chuẩn, xem work/mix.json'


if __name__ == '__main__':
    mix()
