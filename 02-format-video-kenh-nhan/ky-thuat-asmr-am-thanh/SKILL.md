---
name: asmr-am-thanh
description: Làm lớp tiếng ASMR / tiếng động thao tác (gõ đục, dao, cọ, vải lau, khâu, kéo khóa…) cho video đồ da dọc sao cho không giả, không thừa, không câm. CHỈ dùng khi người duyệt yêu cầu ASMR rõ ràng cho video cụ thể; mặc định mọi video chạy hệ câm, chỉ giọng và nhạc nền.
---

# ASMR cho video đồ da: tiếng thật trước, mẫu nhấn sau

## 1. Mục tiêu & Khi nào dùng
> **MẶC ĐỊNH LÀ HỆ CÂM:** tắt hẳn tiếng clip gốc, chỉ **giọng + nhạc nền**, −12,5 LUFS. **Chỉ mở cuốn này khi Người duyệt yêu cầu ASMR rõ ràng, bằng văn bản, cho đúng video đó.** Không có yêu cầu thì dừng ở đây và làm theo `nhan-core`, Bước 5.

- **Dùng khi:** đã có yêu cầu, hoặc sửa một video ASMR bị chê "ồn", "nghe giả", "chỗ có chỗ không".
- **Kết quả:** tiếng thao tác nghe thật, đều, nằm dưới giọng.
- **Ai dùng:** 1 người + 1 AI. AI đo và viết lệnh, **tai người quyết**.

## 2. Đầu vào cần chuẩn bị
- Câu yêu cầu của Người duyệt, chép vào `duyet.md`.
- Clip gốc **còn tiếng**, `voice/voice.mp3`, nhạc nền, bản dựng hình đã chốt.
- Vài mẫu tiếng thật được phép dùng (Mixkit, Freesound, hoặc tự thu): búa gỗ, búa thép, vải, khóa kéo.
- `ffmpeg`, Python có `numpy` (`pip install numpy`).

## 3. Quy trình từng bước

### Bước 1. Soi nguồn âm
```bash
ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 src/clip.mp4   # trống = không có tiếng
ffmpeg -y -v error -ss 3 -t 4 -i src/clip.mp4 -vn work/thu.wav                               # nghe thử
```
- **Tiếng tiếp xúc sạch:** làm lớp chính, ưu tiên clip này.
- **Có nhạc hoặc lời đè:** thử công cụ tách âm; tách bẩn thì coi như không có tiếng.
- **Không có tiếng:** báo trước là video sẽ thưa tiếng hơn, rồi dùng lớp 2.

### Bước 2. Xếp 4 lớp (mỗi mẫu đưa đỉnh về 0 dBFS rồi trừ dB)
1. **Tiếng thật của chính clip:** cắt đúng khung cùng với hình, lọc `highpass=f=88,lowpass=f=13200`, −13 đến −23 dB, mờ 9 ms ở hai đầu. Lệch hình và tiếng là nghe giả ngay.
2. **Mẫu thật nhấn điểm,** chỉ ở va chạm thấy rõ: búa gỗ −16 (nhát mở cảnh), −21 (nhát thường), −25 (dưới lời); búa thép −25, chỉ 4–6 nhát; vải, khóa kéo −16 đến −22, mỗi loại vài lần. Đổi cao độ 0,76–1,0 mỗi nhát để không lặp.
3. **Tiếng tự tạo bằng nhiễu lọc:** chỉ cho ma sát rõ (cọ quét, vải lau), lọc thấp ~5 kHz, **thấp hơn lớp 2 ít nhất 10 dB**. Tiếng ngón tay, tiếng dao, tiếng kẽo kẹt thì bỏ trống còn hơn làm giả.
4. **Nhạc nền** thấp hơn giọng 18–22 dB. Tiếng động được nhỏ hơn cả nhạc.

### Bước 3. Làm cho đều
Mỗi cảnh đều có một lớp tiếp xúc nhỏ (tiếng phòng thật −42 đến −46 dBFS, cầm nắm, vải cọ), nhát gõ chồng lên trên. Đổi cảnh thì hòa 60–120 ms, không cắt cụt về 0.

### Bước 4. Trộn và đo
Xuất riêng lớp tiếng động `work/fx.wav` trước khi cộng giọng và nhạc, rồi đo theo mục 5. Tổng vẫn **−12,5 LUFS, đỉnh ≤ −1,5 dBTP**. Sửa tiếng thì chỉ trộn lại tiếng, không xuất lại hình (`-c:v copy`).

### Cấm
- Ép tổng tiếng động về một con số cố định. Thiếu tiếng thì thêm mẫu thật, không bơm nhiễu.
- Phủ nhiễu liên tục, hoặc tăng nền khi không có lời.
- Tiếng "pop" khi chữ hiện. Mang nhạc có sẵn trong clip nguồn sang.
- Một mẫu lặp y hệt nhiều lần liền.

## 4. Mẫu dùng ngay
**Danh sách nhát gõ** (lập từ ảnh lưới 10 khung/giây)
```
giây   | hành động      | lớp   | mẫu        | dB  | cao độ
0,03   | búa mở cảnh    | 2     | bua_go.mp3 | -16 | 0,80
0,53   | búa            | 2     | bua_go.mp3 | -21 | 0,86
8,48   | lau mặt da     | 1     | tiếng clip | -18 | –
18,66  | kéo khóa       | 2     | khoa.mp3   | -16 | 0,83
```
**Đặt một nhát bằng ffmpeg** (giây 8,48, −21 dB)
```bash
ffmpeg -y -v error -i mau/khoa.mp3 -af "volume=-21dB,adelay=8480:all=1" work/nhat_01.wav
```
**Bài mẫu đầy đủ:** `references/mix_xuong_mau.py` là phần trộn của một video đã được khen. Mốc khung và mức dB là của bài đó, chép cách xếp lớp rồi thay mốc theo video của bạn. Xem tham số bằng `python references/mix_xuong_mau.py --help`.

**Đoạn dặn AI dựng tiếng**
> Nguồn: <có tiếng thật / câm>. Lớp chính là tiếng thật cùng khung hình; mẫu ngoài chỉ nhấn va chạm thấy rõ; tiếng tự tạo chỉ cho <cọ / lau> và thấp hơn mẫu ≥ 10 dB. Không ép mức tổng, không nhiễu liên tục, không pop khi chữ hiện. Xuất riêng work/fx.wav rồi chạy scripts/do_asmr.py, in bảng kết quả.

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
```bash
python scripts/do_asmr.py output/final.mp4 --voice voice/voice.mp3 --fx work/fx.wav
```
**Luôn truyền `--voice`**: khoảng lặng khi đó là đúng lúc giọng nghỉ, nơi người xem nghe rõ tiếng thao tác nhất.

| Chỉ số | LOẠI (câm) | ĐẠT | LOẠI (ồn) | Bài được khen |
|---|---|---|---|---|
| Mức ở khoảng lặng | < −35 dB | −33 đến −27 | > −24 dB | −30,5 |
| Năng lượng > 5 kHz | – | −37 đến −30 | > −28 dB | −33,7 |

| Độ đều của `fx.wav` | LOẠI | Cảnh báo | Bài được khen |
|---|---|---|---|
| Thời lượng im tuyệt đối (< −55 dBFS) | > 30% | – | 13% |
| Khoảng tắt hẳn liền nhau | ≥ 3 giây | 2–3 giây | 1,5 giây |
| Chênh mức giữa các đoạn | > 15 dB | > 12 dB | 11,5 dB |

Script trả mã 1 khi FAIL. WARN thì gửi kèm ghi chú, đừng vá thêm vòng. Mở **New Chat** cho AI đọc bảng số và danh sách nhát gõ, nhưng **phải có người nghe bằng tai nghe và loa điện thoại**; chưa ai nghe thì ghi rõ khi gửi.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Người duyệt nói | Nguyên nhân hay gặp | Sửa |
|---|---|---|
| "Không thấy tiếng" | Nguồn câm, vài nhát dồn ở đầu | Rải mẫu thật theo va chạm nhìn thấy |
| "Ồn quá" | Phủ nhiễu để kéo mức tổng | Bỏ hết nhiễu nền, giữ lớp 1 và 2 |
| "Nghe giả" | Tiếng tổng hợp bằng code | Thay bằng mẫu thật hoặc bỏ trống |
| "Chỗ ồn chỗ tĩnh" | Cảnh không va chạm bị bỏ trống hẳn | Thêm lớp tiếp xúc nhỏ ở mọi cảnh |
