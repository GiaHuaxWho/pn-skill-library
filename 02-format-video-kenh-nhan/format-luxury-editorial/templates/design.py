"""Màu, chữ và các thẻ sáng của khuôn Luxury Editorial."""
from base import *
from functools import lru_cache as cache
from PIL import Image as I, ImageDraw as ID, ImageFilter as FL, ImageFont as IF, ImageOps as IO
gold, paper, ink, brass = '#f3cb82', '#fff6e3', '#251910', '#b08244'
FONTS = DL.get('thu_muc_font', 'src/fonts')


def canvas(w, h, col=(0, 0, 0, 0)):
    return I.new('RGBA', (w, h), col)


@cache(None)
def font(sz, kind='Bold', weight=620):
    """kind: P = Playfair đứng, I = Playfair nghiêng, CTA = chữ câu hỏi cuối, còn lại là độ đậm Be Vietnam Pro."""
    if kind in 'PI':
        f = IF.truetype(f"{FONTS}/PlayfairDisplay{'-Italic' if kind == 'I' else ''}[wght].ttf", sz)
        f.set_variation_by_axes([weight])
        return f
    if kind == 'CTA':
        return IF.truetype(DL.get('font_cta') or f'{FONTS}/BeVietnamPro-ExtraBold.ttf', sz)
    return IF.truetype(f'{FONTS}/BeVietnamPro-{kind}.ttf', sz)


def fit(s, sz, width, kind, weight=620):
    while font(sz, kind, weight).getlength(s) > width:
        sz -= 1
    return font(sz, kind, weight)


def typ(im, xy, txt, f, col, align='mm', stroke=0, sc='#0b0604'):
    d = ID.Draw(im)
    b = d.textbbox((0, 0), txt, font=f, stroke_width=stroke)
    x = xy[0] - (b[0] + b[2]) / 2 if align == 'mm' else xy[0] - b[0]
    d.text((round(x), round(xy[1] - (b[1] + b[3]) / 2)), txt, font=f, fill=col, stroke_width=stroke, stroke_fill=sc)


def shadow(im, r=10, dy=7, pad=32, opacity=.74):
    a = canvas(im.width + pad * 2, im.height + pad * 2)
    mask = I.new('L', a.size)
    mask.paste(im.getchannel('A'), (pad, pad + dy))
    a.putalpha(mask.filter(FL.GaussianBlur(r)).point(lambda t: t * opacity))
    a.alpha_composite(im, (pad, pad))
    return a


@cache(None)
def textimg(txt, sz, kind='P', col=paper, maxw=858, wt=620, sw=0):
    f = fit(txt, sz, maxw, kind, wt)
    b = f.getbbox(txt, stroke_width=sw)
    a = canvas(round(b[2] - b[0]) + 12, round(b[3] - b[1]) + 12)
    typ(a, (a.width / 2, a.height / 2), txt, f, col, stroke=sw)
    return shadow(a, 6, 4, 18)


def tilt(a, degs):
    return a.rotate(degs, resample=I.Resampling.BICUBIC, expand=True)


def put(bg, im, x, y, alpha=1, scale=1):
    """Đặt ảnh theo tâm (x, y)."""
    if alpha <= .002:
        return
    if abs(scale - 1) > .001:
        im = im.resize((round(im.width * scale), round(im.height * scale)), I.Resampling.LANCZOS)
    mask = im.getchannel('A')
    if alpha < .998:
        mask = mask.point(lambda p: p * alpha)
    bg.paste(im, (round(x - im.width / 2), round(y - im.height / 2)), mask)


def lift(bg, im, x, y, t, at, off, dy=46, d=.44, scale=0, alpha=1):
    """Vào từ giây at (trôi lên dy px trong d giây), tắt dần tới giây off."""
    e = ease((t - at) / d)
    p = 1 - (1 - e) ** 1.8
    put(bg, im, x, y + dy * (1 - p), e * ease((off - t) / .36) * alpha, 1 + scale * (1 - p))


def picture(file, second=0):
    """Mở ảnh, hoặc lấy một khung ở giây second nếu là video."""
    assert Path(file).exists(), f'Thiếu ảnh: {file}'
    if Path(file).suffix.lower() not in ('.mp4', '.mov', '.mkv', '.webm'):
        return I.open(file).convert('RGB')
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-ss', str(second), '-i', file, '-frames:v', '1',
                           '-f', 'image2pipe', '-c:v', 'bmp', '-'])
    return I.fromarray(cv.cvtColor(cv.imdecode(np.frombuffer(raw, 'uint8'), 1), cv.COLOR_BGR2RGB))


def kicker(s):
    """Dòng nhãn nhỏ có hai vạch vàng hai bên."""
    a = canvas(920, 56)
    f = fit(s, 29, 670, 'SemiBold')
    typ(a, (460, 28), s, f, gold)
    w = f.getlength(s) / 2
    for x in (460 - w - 115, 460 + w + 26):
        ID.Draw(a).line((x, 28, x + 89, 28), fill=gold, width=2)
    return shadow(a, 5, 4, 16)


def header(i, c):
    """Đầu chương: số thứ tự, tên, địa danh."""
    a = canvas(677, 280)
    typ(a, (12, 35), f"{i + 1:02d}    /    {c['nhan']}", fit(c['nhan'], 30, 420, 'SemiBold'), gold, 'lm')
    typ(a, (10, 135), c['ten'], fit(c['ten'], 116, 591, 'P', 650), paper, 'lm')
    ID.Draw(a).line((12, 237, 70, 237), fill=gold, width=3)
    typ(a, (94, 237), c['dia_danh'], fit(c['dia_danh'], 35, 560, 'Medium'), paper, 'lm')
    return shadow(a, 8, 4)


def doc(web):
    """Ảnh chụp trang web trong khung cửa sổ trình duyệt sáng. cat = [trái, trên, phải, dưới] theo điểm ảnh."""
    im = picture(web['anh'])
    if web.get('cat'):
        im = im.crop(web['cat'])
    w = 834
    im = im.resize((w, round(im.height * w / im.width)), I.Resampling.LANCZOS)
    im = im.crop((0, 0, w, min(620, im.height)))       # trang dài thì chỉ lấy phần đầu
    a = canvas(w + 6, im.height + 69, '#e1bd7a')
    d = ID.Draw(a)
    d.rounded_rectangle((2, 2, w + 3, 78), 11, fill='#262324')
    for k, col in enumerate(['#d7a16e', '#d8be92', '#a29077']):
        d.ellipse((24 + 24 * k, 26, 36 + 24 * k, 38), fill=col)
    d.rounded_rectangle((123, 12, w - 122, 52), 19, fill='#45403c')
    typ(a, (w // 2, 32), web['ten_mien'], fit(web['ten_mien'], 24, 560, 'Medium'), '#fff5e2')
    a.paste(im, (3, 65))
    m = I.new('L', a.size)
    ID.Draw(m).rounded_rectangle((0, 0, a.width - 1, a.height - 1), 12, fill=255)
    a.putalpha(m)
    return shadow(a, 14, 11, 44, .85)


def seal(s):
    """Huy hiệu tròn viền vàng: dòng trên, số lớn, dòng dưới."""
    a = canvas(260, 260)
    d = ID.Draw(a)
    for r, col, w in ((3, gold, 4), (10, '#956834', 2), (20, gold, 2)):
        d.ellipse((r, r, 259 - r, 259 - r), fill='#211910ee' if r == 3 else None, outline=col, width=w)
    typ(a, (130, 70), s.get('tren', ''), font(19, 'SemiBold'), gold)
    typ(a, (130, 130), s['so'], fit(s['so'], 77, 203, 'P', 700), paper)
    if s.get('duoi'):
        typ(a, (130, 191), s['duoi'], font(23, 'SemiBold'), gold)
    else:
        d.line((90, 191, 170, 191), fill=brass, width=2)
        d.polygon([(123, 191), (130, 184), (137, 191), (130, 198)], fill=gold)
    return tilt(shadow(a, 10, 6), -6)


def grain(pic):
    """Thẻ cận vân da."""
    a = canvas(535, 337, '#f9edda')
    a.paste(IO.fit(pic, (513, 315), method=I.Resampling.LANCZOS), (11, 11))
    ID.Draw(a).rectangle((4, 4, 530, 332), outline='#bc945a', width=2)
    typ(a, (132, 292), 'Ảnh minh họa', font(23, 'Medium'), '#fff9ea', stroke=2)
    return tilt(shadow(a), 2.8)


def fact(head, sub):
    """Thẻ giấy một dữ kiện."""
    a = canvas(423, 197, paper)
    d = ID.Draw(a)
    d.rectangle((8, 8, 414, 188), outline=brass, width=2)
    typ(a, (211, 69), head, fit(head, 59, 367, 'P', 660), ink)
    d.line((172, 119, 250, 119), fill=brass, width=2)
    typ(a, (211, 150), sub, fit(sub, 30, 370, 'SemiBold'), '#684320')
    return shadow(a, 12, 9)


def recap(c):
    """Thẻ tóm tắt ngang: ảnh, tên, dòng phụ, số."""
    a = canvas(804, 199, paper)
    a.paste(IO.fit(picture(c['anh'], c.get('giay', 0)), (211, 183), method=I.Resampling.LANCZOS), (8, 8))
    typ(a, (252, 66), c['dau'], fit(c['dau'], 61, 330, 'P', 650), ink, 'lm')
    typ(a, (253, 147), c['phu'], fit(c['phu'], 31, 330, 'Medium'), ink, 'lm')
    typ(a, (678, 99), c['so'], fit(c['so'], 54, 190, 'P', 640), '#845826')
    return shadow(a, 12, 9)


def point(label):
    """Chấm địa điểm có nhãn, dùng trên bản đồ ở phần mở đầu."""
    a = canvas(224, 80)
    d = ID.Draw(a)
    d.ellipse((6, 17, 52, 63), fill='#8b5124a2', outline='#ffdc86', width=2)
    d.ellipse((18, 29, 40, 51), fill='#ffe6a0', outline='#805127', width=2)
    f = fit(label, 27, 140, 'SemiBold')
    d.rounded_rectangle((61, 15, 81 + f.getlength(label), 65), 7, fill='#19110de8')
    typ(a, (71, 40), label, f, paper, 'lm')
    return shadow(a, 5, 3, 12)
