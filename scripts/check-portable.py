"""Cổng chặn trước khi chia sẻ tủ sách: tìm nội dung chỉ chạy được trên một máy.

Chạy:  python -X utf8 scripts/check-portable.py
Thoát 0 khi không có vi phạm, thoát 1 khi còn, kèm file, dòng và chuỗi vi phạm.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')     # Windows vẫn in đúng chữ Việt khi thiếu -X utf8
ROOT = Path(__file__).resolve().parent.parent
SELF = Path(__file__).resolve()
TEXT = {'.md', '.py', '.json', '.ps1', '.yaml', '.yml', '.txt'}
SO_CUON = 30
SO_NGAN = 5

LUAT = {
    'đường dẫn ổ cứng': [r'[CD]:[/\\](Work|Users|Gemini|Program Files)',
                         r'(?<![A-Za-z])[A-Za-z]:\\{1,2}[A-Za-z_]', r'(?<![A-Za-z])[A-Z]:/[A-Za-z_]',
                         r'file:///', r'(?<![\w.])/(?:[cd]/(?:Work|Users)|Users|home)/\w'],
    'máy chủ cá nhân': [r'127\.0\.0\.1', r'localhost:\d+', r'dpdns\.org'],
    'tên riêng cá nhân': [r'\bHứa\b', r'HuaOS', r'\bhongs\b'],
    'ID cá nhân': [r'2a52efaa-', r'214d472aedf650f0', r'1CEYEl2fE1FOamQWRggpH07pxzFO2JFAuiB35ADjAhz8', r'1nYcIyJ5',
                   r'1UhpnEEu', r'1Hax1RTG', r'1k30zPLp', r'1nP2RDti',
                   r'\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b'],
    'model / tool nội bộ': [r'Astra 6\.3', r'Terra 6\.1', r'Opus 5\.6', r'luna 6\.0', r'Sol 6\.1', r'\bNeon\b', r'AGY Tổng',
                            r'\bAGY\b', r'muse-batch', r'balign\.cmd', r'fidx\.cmd', r'vqc\.cmd', r'kenh-xuong-2\\_da-bo'],
    'file ma': [r'tools[/\\][\w-]+\.(?:py|mjs|js|cmd|ps1)', r'SOP_QUY_TRINH_VA_PHAN_VAI\.md', r'muse-inbox', r'muse-outbox',
                r'muse_dl\.py', r'muse_put\.py', r'BRIEF_(?:ASTRA|TERRA|CODEX_MAU)\.md', r'video-edit[/\\]', r'vpc-knowledge'],
    'khóa bí mật': [r'\bEAA[A-Za-z0-9]{40,}', r'\bsk-[A-Za-z0-9_-]{20,}', r'\bAIza[\w-]{30,}', r'\bgh[pousr]_[A-Za-z0-9]{30,}'],
}
LUAT = [(ten, re.compile(m)) for ten, ds in LUAT.items() for m in ds]
# Không gắn cứng link Drive/Sheet thật ở bất kỳ file nào (kể cả file cấu hình mẫu) vì repo công khai.
DRIVE = re.compile(r'(?:drive|docs)\.google\.com/\S*[A-Za-z0-9_-]{20,}')
# Đường dẫn trỏ tới file kèm sách phải có thật.
THAM_CHIEU = re.compile(r'(?<![\w/.<>-])((?:references|templates|scripts|fonts|config)/[\w./\-\[\]]+\.\w+)')
LINK = re.compile(r'\]\((?!https?:|mailto:|#)([^)#\s]+)')
MUC = {1: r'', 2: r'', 3: r'', 4: r'', 5: r'(?i)checklist', 6: r'(?i)lỗi'}

loi = []


def bao(file, dong, ten, chuoi):
    loi.append(f'{file.relative_to(ROOT).as_posix()}:{dong}: [{ten}] {chuoi}')


def goc_sach(file):
    for cha in file.parents:
        if (cha / 'SKILL.md').exists():
            return cha
        if cha == ROOT:
            return ROOT


def quet(file):
    try:
        text = unicodedata.normalize('NFC', file.read_text(encoding='utf-8-sig'))
    except UnicodeDecodeError as e:
        return bao(file, 1, 'không phải UTF-8', str(e))
    if file.suffix == '.json':
        try:
            json.loads(text)
        except ValueError as e:
            bao(file, getattr(e, 'lineno', 1), 'JSON hỏng', str(e))
    sach = goc_sach(file)
    for n, dong in enumerate(text.splitlines(), 1):
        for ten, mau in LUAT:
            for m in mau.finditer(dong):
                bao(file, n, ten, m.group(0))
        if (m := DRIVE.search(dong)):
            bao(file, n, 'link Drive/Sheet gắn cứng', m.group(0))
        if file.suffix != '.md':
            continue
        for m in THAM_CHIEU.finditer(dong):
            if not any((g / m.group(1)).exists() for g in (sach, ROOT, file.parent)):
                bao(file, n, 'trỏ tới file không có', m.group(1))
        for m in LINK.finditer(dong):
            if not (file.parent / m.group(1)).exists():
                bao(file, n, 'link gãy', m.group(1))


def kiem_sach(file):
    text = file.read_text(encoding='utf-8-sig').replace('\r\n', '\n')
    dau = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not dau or not all(re.search(rf'(?m)^{k}:\s*\S', dau.group(1)) for k in ('name', 'description')):
        bao(file, 1, 'frontmatter', 'thiếu name hoặc description')
    than = re.sub(r'(?ms)^```.*?^```', '', text)
    muc = {int(so): ten for so, ten in re.findall(r'(?m)^## (\d+)\.\s*(.+)$', than)}
    for so, mau in MUC.items():
        if so not in muc or not re.search(mau, muc[so]):
            bao(file, 1, 'khung 6 mục', f'thiếu hoặc sai mục {so}')
    if 'New Chat' not in than:
        bao(file, 1, 'khung 6 mục', 'chưa hướng dẫn chấm bằng New Chat')


files = sorted(p for p in ROOT.rglob('*') if p.is_file() and p.suffix.lower() in TEXT
               and '.git' not in p.relative_to(ROOT).parts and p.resolve() != SELF)
for p in files:
    quet(p)
sach = sorted(ROOT.glob('0*/*/SKILL.md'))
for p in sach:
    kiem_sach(p)
if len(sach) != SO_CUON or len({p.parts[-3] for p in sach}) != SO_NGAN:
    loi.append(f'README.md:1: [số cuốn] có {len(sach)} cuốn, cần {SO_CUON} cuốn trong {SO_NGAN} ngăn')

print('\n'.join(loi))
print(f'Đã quét {len(files)} file, {len(sach)} cuốn: {len(loi)} vi phạm. {"LOẠI" if loi else "ĐẠT"}')
sys.exit(1 if loi else 0)
