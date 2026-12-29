"""Dựng trọn video từ work/du_lieu.json.

python work/build.py           dựng (tự làm nền và tiếng nếu chưa có)
python work/build.py --thu     xuất qc/thu.jpg gồm 16 khung để xem trước, chưa dựng
python work/build.py --nen     làm lại lớp nền rồi dựng (khi đổi footage hoặc mốc nền)
python work/build.py --mix     trộn lại tiếng, giữ nguyên hình đã dựng
"""
import argparse
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for flag in ('--thu', '--nen', '--mix'):
    ap.add_argument(flag, action='store_true')
args = ap.parse_args()
from bisect import bisect_right
from design import *
from mix import mix

script = Path('voice/loi_thoai_chot.txt').read_text(encoding='utf-8-sig').split()
assert len(script) == len(words), f'Lời có {len(script)} chữ, words.json có {len(words)} chữ: chạy lại can_chu.py'


def lines(limit=30):
    """Ngắt dòng phụ đề: tối đa 30 ký tự, ưu tiên ngắt sau dấu câu. ngat_dong trong dữ liệu thắng cách tự ngắt."""
    if DL.get('ngat_dong'):
        groups = [s.split() for s in DL['ngat_dong']]
        assert sum(groups, []) == script, 'ngat_dong không khớp từng chữ với loi_thoai_chot.txt'
    else:
        groups = [[]]
        for w in script:
            if groups[-1] and len(' '.join(groups[-1] + [w])) > limit:
                groups.append([])
            groups[-1].append(w)
            if w[-1] in '.?!…,;:' and len(groups[-1]) > 1:
                groups.append([])
        groups = [g for g in groups if g]
    long = [' '.join(g) for g in groups if len(' '.join(g)) > limit]
    assert not long, f'Dòng phụ đề quá {limit} ký tự: {long}'
    return groups


groups = lines()
firsts = np.cumsum([0] + [len(g) for g in groups]).tolist()
starts = [w['start'] for w in words]
dump('work/phu_de.json', [dict(tu=words[a]['start'], den=words[b - 1]['end'], dong=' '.join(g))
                          for a, b, g in zip(firsts, firsts[1:], groups)])


@cache(20)
def subtitle(k):
    """Dòng phụ đề chứa chữ thứ k, sáng dần tới chữ đó."""
    j = bisect_right(firsts, k) - 1
    s = ' '.join(groups[j])
    f = fit(s, 53, 850, 'Bold')
    a = canvas(round(f.getlength(s)) + 52, 102)
    d = ID.Draw(a)
    d.rounded_rectangle((1, 2, a.width - 2, 99), 15, fill=(10, 7, 5, 176))
    b = f.getbbox(s)
    y = round(50 - (b[1] + b[3]) / 2)
    for text, col in ((s, '#c0b7ac'), (' '.join(groups[j][:k - firsts[j] + 1]), '#ffffff')):
        d.text((26, y), text, font=f, fill=col, stroke_width=2, stroke_fill='#0e0b09')
    return a


tag = cache(None)(kicker)
KIND = {'thuong': ('P', paper), 'nghieng': ('I', gold)}


class Edit:
    def __init__(self):
        self.mo = DL['mo_dau']
        self.map = I.open(self.mo['ban_do']['anh']).convert('RGBA') if self.mo.get('ban_do') else None
        self.pins = [point(p['nhan']) for p in self.mo.get('diem', [])]
        self.pages = []
        for i, c in enumerate(DL['chuong']):
            v = c.get('van_da')
            self.pages.append(dict(
                dau=header(i, c), web=doc(c['web']) if c.get('web') else None,
                huy_hieu=seal(c['huy_hieu']) if c.get('huy_hieu') else None,
                van_da=grain(picture(v['anh'], v.get('giay', 0))) if v else None,
                the=fact(c['the']['dau'], c['the']['phu']) if c.get('the') else None))
        self.recaps = [recap(c) for c in DL.get('tom_tat', {}).get('the', [])]

    def opening(self, im, t):
        m = self.mo
        a = ease((m['den'] - t) / .52)
        if a <= 0:
            return
        put(im, tag(m['nhan']), 515, 200, a)
        for k, (s, kind) in enumerate(m['dong']):
            put(im, textimg(s, 124, *KIND[kind], 860, 660, 1), 515, 323 + 146 * k, a)
        if self.map:
            put(im, self.map, 529, 955, a * ease((t - m['ban_do']['luc']) / .71))
        for pin, p in zip(self.pins, m.get('diem', [])):
            e = ease((t - p['luc']) / .4)
            put(im, pin, p['x'], p['y'] + (1 - e) * 19, e * a)
        if m.get('chot'):
            lift(im, textimg(m['chot']['chu'], 51, 'I', paper, 830, 600), 510, 1379, t, m['chot']['luc'], m['den'], 26)

    def chapter(self, im, t, c, p):
        if t < c['tu'] - .15 or t >= c['den'] + .19:
            return
        end = c['den'] + .13
        lift(im, p['dau'], 409, 331, t, c['tu'] - .11, end, 24, .54)
        v = c.get('van_da')
        if p['web']:
            # Ảnh web lùi lại khi thẻ vân da đến
            back = ease((t - v['luc'] + .12) / .75) if v else 0
            lift(im, p['web'], 510, 793 - back * 36, t, c['web']['luc'], end, 53, .48, 0, 1 - .24 * back)
        if p['huy_hieu']:
            lift(im, p['huy_hieu'], 840, 327, t, c['huy_hieu']['luc'], end, -12, .46, .22)
        if v:
            lift(im, p['van_da'], 383, 1132, t, v['luc'], end, 71, .49, -.04)
            if v.get('nhan'):
                lift(im, textimg(v['nhan'], 45, 'I', paper, 400, 610, 1), 766, 1038, t, v['luc'] + .13, end, 22, .32)
        if p['the']:
            lift(im, p['the'], 719, 1186, t, c['the']['luc'], end, 40, .40, -.06)

    def frame(self, arr, n):
        t = n / F
        im = I.fromarray(cv.cvtColor(arr, cv.COLOR_BGR2RGB))
        self.opening(im, t)
        for c, p in zip(DL['chuong'], self.pages):
            self.chapter(im, t, c, p)
        s = DL.get('tom_tat')
        if s and s['tu'] <= t < s['den'] + .1:
            lift(im, tag(s['nhan']), 510, 318, t, s['tu'], s['den'], 25, .48)
            for i, (pic, c) in enumerate(zip(self.recaps, s['the'])):
                lift(im, pic, 510, 684 + i * 250, t, c['luc'], s['den'], 47, .47)
        k = DL.get('ket')
        if k and k['tu'] <= t < k['den'] + .1:
            lift(im, tag(k['nhan']), 510, 240, t, k['tu'], k['den'], 28)
            for i, r in enumerate(k['dong']):
                lift(im, textimg(r['chu'], 85, *KIND[r['kieu']], 843, 660, 1), 510, 382 + 115 * i, t, r['luc'], k['den'], 25, .34)
        q = DL['cta']
        if t >= q['tu']:
            lift(im, tag(q['nhan']), 510, 268, t, q['tu'], D + 1, 21, .29)
            for i, r in enumerate(q['dong']):
                lift(im, textimg(r['chu'], 116, 'CTA', '#FFDF00', 842, 650, 8), 510, 440 + 147 * i, t, r['luc'], D + 1, 15, .32, -.1)
        put(im, subtitle(max(0, bisect_right(starts, t + 1 / 60) - 1)), 508, 1494)
        return cv.cvtColor(np.array(im), cv.COLOR_RGB2BGR)


def preview(edit):
    cap = cv.VideoCapture(base_path)
    sheet = []
    for n in np.linspace(0, N - 1, 16).round().astype(int):
        cap.set(cv.CAP_PROP_POS_FRAMES, int(n))
        ok, fr = cap.read()
        assert ok, n
        im = cv.resize(edit.frame(fr, n), (270, 480), interpolation=cv.INTER_AREA)
        cv.putText(im, f'{n / F:.1f}s', (8, 24), 0, .6, (80, 255, 255), 2)
        sheet.append(im)
    cap.release()
    cv.imwrite('qc/thu.jpg', np.vstack([np.hstack(sheet[k:k + 8]) for k in (0, 8)]), [1, 92])
    print('Xem qc/thu.jpg')


def render(edit):
    cap = cv.VideoCapture(base_path)
    temp = 'work/dang_dung.mp4'
    pipe = writer(temp, 16, ['-i', mix_path, '-map', '0:v', '-map', '1:a', '-c:a', 'copy'])
    for n in range(N):
        ok, fr = cap.read()
        assert ok, f'Lớp nền hết ở khung {n}: chạy lại với --nen'
        im = edit.frame(fr, n)
        if n == 0:
            cv.imwrite(thumb, im)
        pipe.stdin.write(im.tobytes())
        if n % 300 == 0:
            print(f'{n}/{N}', flush=True)
    pipe.stdin.close()
    assert pipe.wait() == 0
    cap.release()
    os.replace(temp, out)
    print('Xong', out)


if __name__ == '__main__':
    if args.mix:
        assert Path(out).exists(), 'Chưa có output/final.mp4, chạy build.py trước'
        mix()
        sp.run(['ffmpeg', '-y', '-v', 'error', '-i', out, '-i', mix_path, '-map', '0:v', '-map', '1:a', '-c', 'copy',
                '-movflags', '+faststart', 'work/dang_dung.mp4'], check=True)
        os.replace('work/dang_dung.mp4', out)
    else:
        cap = cv.VideoCapture(base_path)
        if args.nen or not cap.isOpened() or int(cap.get(cv.CAP_PROP_FRAME_COUNT)) != N:
            cap.release()
            backgrounds()
        cap.release()
        edit = Edit()
        if args.thu:
            preview(edit)
        else:
            mix()
            render(edit)
