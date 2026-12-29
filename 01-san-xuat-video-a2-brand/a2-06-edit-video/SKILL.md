---
name: edit-a2
description: Dựng video A2.7 dọc 9:16 từ giọng, giờ từng từ và bảng cảnh bằng CapCut, Premiere hoặc ffmpeg. Dùng khi đã có đủ giọng và footage, hoặc khi video bị trả và cần sửa hình.
---

# EDIT-A2: dựng

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** đã có `voice.mp3`, `words.json`, bảng cảnh và footage đã lọc; hoặc video bị trả vì hình.
- **Kết quả:** `output/final.mp4` 1080×1920, 30 fps, 40–90 giây, và `output/thumbnail.png`.
- **Ai dùng:** 1 người + 1 AI. Dựng tay trên CapCut / Premiere, hoặc nhờ AI viết lệnh `ffmpeg`.

**Cách chạy bằng 1 AI:** dùng tiếp phiên của `a2-05-media-voice`. Dựng xong mở **New Chat** cho `a2-07-qc-video-vck` chấm.

## 2. Đầu vào cần chuẩn bị
- Bảng cảnh có giây, cụm lời, file, giây vào, khung.
- `references/loi-hay-bi-tra.md` (bắt buộc đọc) và `references/nhip-video-mau.md`.
- Nhạc nền không lời, khác 3 video gần nhất. Font phụ đề của kênh `DT Phudu`; chưa có thì dùng `Be Vietnam Pro ExtraBold`.

## 3. Quy trình từng bước
1. **Đặt giọng, rồi cắt hình theo giọng.** Mốc cắt lấy từ `words.json`: cắt đúng **đầu cụm lời**.
2. **Đưa mọi clip về cùng khuôn** 1080×1920, 30 fps, bỏ tiếng gốc:
```bash
# clip ngang: cắt tràn khung dọc, lấy giữa
ffmpeg -y -v error -ss 3.2 -t 0.9 -i src/clip.mp4 -an -vf "crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920:flags=lanczos,setsar=1,fps=30" -c:v libx264 -crf 16 work/c01.mp4
```
3. **Phụ đề:** trắng viền đen, 2–5 từ một dòng, cỡ 64–68 px, tâm y ≈ 78% khung, trong x 80–940. Câu hỏi cuối màu vàng `#FFDF00`, giữ dấu "?".
4. **Trộn tiếng** theo lệnh ở mục 4: chỉ giọng và nhạc, nhạc thấp hơn giọng **18–22 LU**, tổng **−12,5 LUFS**, đỉnh **≤ −1,5 dBTP**.
5. **Xuất ảnh lưới, xem từng ô:** tắt tiếng có hiểu không, đọc cụm lời có khớp không.
6. **Chạy số đo** ở mục 5. Hỏng thì sửa, dựng lại.
7. Trả lời từng dòng trong `loi-hay-bi-tra.md` rồi mới đem chấm.

### Luật dựng
| Mục | Luật |
|---|---|
| 0–3 giây | 3–4 cảnh, vật đang được hỏi, có chuyển động, **không mặt chị Nhạn**. Chữ vàng hai dòng, tắt trước khi chị Nhạn hiện ít nhất một khung |
| Cảnh | Mỗi cụm lời một cảnh toàn khung, 0,7–2 giây. Không quá 3,2 giây |
| Đổi loại hình | Không quá 2 cảnh liền cùng loại (tay thợ, vật, người, địa điểm, thành phẩm) |
| Chị Nhạn | 3–5 lượt nói. Lượt đầu ngay sau hook, lượt cuối là câu hỏi |
| Khung ghép | Mặc định không dùng. Chỉ chia đôi khi chị Nhạn đang nói và phần trên đúng lời. Không xếp chồng hình khác ý |
| Motion | Tối đa 3. Chỉ khi hình thật không kể được. Phải luôn động, nền là vật đang giải thích |
| Clip ngang | Cắt tràn. Nền mờ chỉ khi cắt mất vật chính |
| Phóng | Nguồn 1080 không quá 1,2 lần; 720p ngang chỉ nằm trong khung ghép |
| Thành phẩm | Một lần giữa video, một lần kết. Kết đứng vững, trọn túi, không quay lại chế tác |
| Màu | Một công thức cho mọi cảnh: `eq=saturation=1.07,colorbalance=rs=0.014:rm=0.010:rh=0.020:bh=0.010`. Nguồn tối thêm `gamma=1.15–1.25` từng cảnh |
| Tiếng | Chỉ giọng và nhạc. Nhạc vào ở đoạn đã có nhịp |
| Bìa | Trên: vật chính nét. Giữa: 4–7 từ. Dưới: chị Nhạn mở mắt cười. Đặt ở 3 khung đầu |

### Sửa khi bị trả
Sửa đúng nguyên nhân rồi soát cả video tìm chỗ cùng lỗi. Giữ bản cũ (`work/final_<ngày>.mp4`) để so. Đừng vá bằng hiệu ứng.

## 4. Mẫu dùng ngay
**Trộn tiếng** (ví dụ video dài 57 giây):
```bash
# 1. Đo giọng và nhạc, đọc dòng "I:" cuối cùng
ffmpeg -hide_banner -nostats -i voice/voice.mp3 -af ebur128 -f null -
ffmpeg -hide_banner -nostats -i assets/nhac.mp3 -af ebur128 -f null -
# 2. Độ chỉnh nhạc = LUFS giọng − 20 − LUFS nhạc. Giọng −18,9 và nhạc −17,2 thì ra −21,7 dB
ffmpeg -y -v error -i voice/voice.mp3 -stream_loop -1 -i assets/nhac.mp3 -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,apad[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=-21.7dB,afade=t=in:d=0.6,afade=t=out:st=55.2:d=1.8[b];[v][b]amix=inputs=2:duration=shortest:normalize=0[m]" -map "[m]" -t 57 work/tron.wav
# 3. Đo lượt 1
ffmpeg -hide_banner -nostats -i work/tron.wav -af loudnorm=I=-12.5:TP=-2:LRA=11:print_format=json -f null -
# 4. Lượt 2: điền 5 số vừa đo (input_i, input_tp, input_lra, input_thresh, target_offset)
ffmpeg -y -v error -i work/hinh.mp4 -i work/tron.wav -map 0:v -map 1:a -af "loudnorm=I=-12.5:TP=-2:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true" -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest output/final.mp4
```
**Dựng bằng CapCut:** kéo giọng vào trước, bật phụ đề tự động rồi sửa theo lời chốt, cắt hình ở đầu cụm phụ đề, tắt tiếng mọi clip, hạ nhạc tới khi thấp hơn giọng 18–22 LU, xuất 1080p 30 fps, rồi đo lại bằng lệnh ở mục 5.

**Prompt cho AI dựng:** *"Đây là bảng cảnh, words.json và danh sách file. Viết một script dựng bằng ffmpeg: mỗi cảnh một lệnh cắt về 1080×1920 30 fps, nối lại, đốt phụ đề ASS. Trước khi chạy, in bảng cảnh và báo cảnh nào dài hơn 3,2 giây hoặc vượt độ dài nguồn."*

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of default=nw=1 output/final.mp4
ffmpeg -hide_banner -nostats -i output/final.mp4 -vn -af ebur128=peak=true -f null -
ffmpeg -hide_banner -nostats -i output/final.mp4 -an -vf "blackdetect=d=0.1:pix_th=0.1,freezedetect=n=0.003:d=0.3" -f null -
ffmpeg -y -v error -i output/final.mp4 -vf "fps=2,scale=216:-1,tile=8x15" -frames:v 1 -update 1 qc/luoi.jpg
```
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Khung | 1080×1920, 30 fps, h264 + aac 48 kHz | Khác |
| Độ to | −12,5 ± 0,5 LUFS, đỉnh ≤ −1,5 dBTP | Ngoài khoảng |
| Đen, đứng hình | Không có dòng `black_start`, `freeze_start` | Có, mà không cố ý |
| 0–3 giây | 3–4 cảnh, không mặt chị Nhạn | Một cảnh tĩnh |
| Phụ đề | Đủ dấu, không vắt qua điểm cắt | Sai chữ, đè mặt |
| Kết | Thành phẩm trọn, đứng vững | Tắt giữa động tác |

Đủ hết thì mở **New Chat** cho `a2-07-qc-video-vck` chấm trước khi gửi Người duyệt.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Phụ đề vắt qua điểm cắt | Dời điểm cắt vào khe nghỉ gần nhất |
| Hình giật vì nguồn 24/25 fps | Không kéo chậm; cảnh nền cần chậm thì nội suy `minterpolate`, tránh cảnh có tay |
| Nhạc nghe mất hẳn trên điện thoại | Kiểm lại khoảng 18–22 LU, thử nhạc có tiếng trung rõ hơn |
| Clip hết sớm, đứng khung cuối | Giây vào + độ dài phải nhỏ hơn độ dài nguồn |
| Màu các nguồn chênh nhau | Chỉnh gamma từng cảnh trước, rồi mới áp công thức chung |

Danh sách đầy đủ: `references/loi-hay-bi-tra.md`.
