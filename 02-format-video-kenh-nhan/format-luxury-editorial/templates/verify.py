"""Kiểm output/final.mp4: khung hình, âm lượng, đứng hình, khung đen; xuất ảnh lưới vào qc/.

python work/verify.py      trả mã 0 khi đạt, 1 khi có lỗi
"""
from base import *
from mix import meter

errors = []


def need(ok, msg):
    print(('ĐẠT  ' if ok else 'LỖI  ') + msg)
    if not ok:
        errors.append(msg)


info = json.loads(sp.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', out]))
v = next(s for s in info['streams'] if s['codec_type'] == 'video')
a = next(s for s in info['streams'] if s['codec_type'] == 'audio')
need((v['width'], v['height'], v['r_frame_rate']) == (W, H, '30/1'), f"Khung {v['width']}x{v['height']}, {v['r_frame_rate']} fps")
need(int(v['nb_frames']) == N, f"Số khung {v['nb_frames']}, cần {N}")
need(a['codec_name'] == 'aac' and a['sample_rate'] == '48000', f"Tiếng {a['codec_name']} {a['sample_rate']} Hz")
stats = meter(out)
need(abs(float(stats['input_i']) + 12.5) <= .5, f"Độ to {stats['input_i']} LUFS, cần -12,5 ± 0,5")
need(float(stats['input_tp']) <= -1.5, f"Đỉnh {stats['input_tp']} dBTP, cần <= -1,5")
log = sp.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-vf', 'freezedetect=n=0.003:d=0.3,blackdetect=d=0.1:pix_th=0.1',
              '-an', '-f', 'null', '-'], capture_output=True).stderr.decode('utf8', 'replace')
Path('qc/dung_hinh.txt').write_text('\n'.join(l for l in log.splitlines() if 'freeze' in l or 'black_' in l), encoding='utf8')
need('freeze_start' not in log, f"Đứng hình: {log.count('freeze_start')} đoạn (qc/dung_hinh.txt)")
need('black_start' not in log, f"Khung đen: {log.count('black_start')} đoạn")
gap = load('work/mix.json')['difference']
need(18 <= gap <= 22, f'Nhạc thấp hơn giọng {gap} dB, cần 18-22')

cap = cv.VideoCapture(out)
pick = set(np.linspace(0, N - 1, 12).round().astype(int).tolist())
sheet, line = [], []
for n in range(N):
    ok, fr = cap.read()
    if not ok:
        break
    if n in pick:
        sheet.append(cv.resize(fr, (306, 544), interpolation=cv.INTER_AREA))
    if n % 15 == 0:
        line.append(cv.resize(fr, (162, 288), interpolation=cv.INTER_AREA))
cap.release()
cv.imwrite('qc/sheet12.jpg', np.vstack([np.hstack(sheet[j:j + 4]) for j in range(0, 12, 4)]), [1, 94])
line += [line[0] * 0] * (-len(line) % 12)
cv.imwrite('qc/luoi_2fps.jpg', np.vstack([np.hstack(line[j:j + 12]) for j in range(0, len(line), 12)]), [1, 90])
dump('qc/so_do.json', dict(loi=errors, am_thanh=stats, so_khung=N))
print(f"{'CÓ ' + str(len(errors)) + ' LỖI' if errors else 'KỸ THUẬT ĐẠT'}. Tự xem qc/sheet12.jpg và qc/luoi_2fps.jpg.")
sys.exit(1 if errors else 0)
