---
name: vpc-nhan-core
description: >
  Khung chuẩn chung của các kênh Chị Nhạn (Vân Phong Các): xưng "Nhạn", giọng đọc, màu, phụ đề, -12,5 LUFS, nhạc thấp hơn giọng 18–22 LU,
  thumbnail 3 tầng, luật nguồn hình, chống trùng, QC. Không quy định thời lượng hay số cảnh Chị Nhạn: theo đúng MỘT skill tuyến
  (nhan-a1 / a2 / a3 / a4). Kịch bản: nhan-content. Không dùng cho Kênh Xưởng.
---

# Kênh Nhạn: khung chuẩn chung

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** làm bất kỳ video nào cho *Nhạn 1 - Xưởng Da Thủ Công*, *Nhạn 2 - Soi Đồ Da*, *Nhạn 3 - Ghiền Đồ Da*. Kênh Xưởng dùng `xuong-editor-hang-nha`.
- **Kết quả:** mọi video cùng một giọng, một màu, một chuẩn âm thanh, dù ai dựng.
- **Ai dùng:** 1 người + 1 AI bất kỳ (Claude, ChatGPT/Codex hoặc Gemini).
- **Thứ tự ưu tiên khi lệch nhau:** lời Người duyệt → skill tuyến (`nhan-a1-viral-hook`, `nhan-a2-kien-thuc`, `nhan-a3-cam-xuc`, `nhan-a4-san-pham`) → file này.

**Cách chạy bằng 1 AI:** phiên 1 viết và dựng. Hai lần chấm (lời, video) mở **New Chat** trên chính AI đó, chỉ dán file, không dán lời giải thích.

## 2. Đầu vào cần chuẩn bị
- `workspace.json` sao chép từ `config/workspace.example.json`: kênh, thư mục, `voice_id`, thông số âm thanh.
- Chủ đề và tuyến (A1–A4), mã hướng trong `nhan-content`.
- Footage dọc `1080×1920` hoặc ngang 4K, clip Chị Nhạn, ảnh túi thật.
- `ffmpeg`, `ffprobe`; CapCut hoặc Premiere nếu dựng tay; TTS bất kỳ hoặc giọng thu thật.

## 3. Quy trình từng bước

### Bước 1. Kiểm trùng trước khi viết
1. So **chủ đề** với danh sách video đã làm (Sheet hoặc file danh sách), tìm cả dạng không dấu.
2. So **nguồn hình** theo link, độ dài, món đồ và khung hình. Cùng một video có mã khác nhau trên YouTube, Instagram, TikTok.
3. So với danh sách chủ đề đã bị loại.

Trùng đề tài hoặc nguồn thì bỏ. Clip đã dùng phải cách **ít nhất 3 video** mới dùng lại. Thiếu nguồn đạt thì bỏ video, không cố dựng.

### Bước 2. Lời và giọng
- Xưng **"Nhạn"**, gọi người xem **"bạn / mọi người"**, khách là **"bạn khách / anh khách"**. Không "em", không "anh chị". Kể dịu, có góc nhìn riêng của Nhạn.
- Hook không chào (tuyến A3 được chào nhẹ). Không tự nhận VPC là nhà mốt hay đơn vị gia công.
- Được hư cấu tình huống, nhân vật để kể chuyện. **Tuyệt đối không bịa thông tin sản phẩm** (độ bền, chất liệu, công đoạn hình không chứng minh).
- Bán nhẹ nếu tuyến cho phép: "Nhạn nhận làm thêm…". Không giá, khuyến mãi, "mua ngay".
- **Người duyệt duyệt chữ xong mới tạo giọng.** Sửa chữ miễn phí, tạo lại giọng tốn credit. Tốc độ đọc 1,1.
- Tạo giọng một lần. Đứt mạng thì xem lịch sử tác vụ trước khi tạo lại. Lời gửi TTS đủ chấm phẩy; phụ đề bỏ dấu câu.
- Kiểm đủ chữ: `whisper voice/voice.mp3 --model small --language vi --word_timestamps True --output_format all --output_dir voice` (Windows đặt `PYTHONUTF8=1`).

### Bước 3. Chọn hình
- **Chị Nhạn:** trong thân video là **công đoạn thật** (mài cạnh, sơn cạnh, đục lỗ, xỏ chỉ, khâu, cắt, lạng, bôi keo), đúng trình tự. Không dùng clip tạo dáng, chỉ tay, nhìn máy ở thân (chỉ cắt làm thumbnail); tuyến A2 có ngoại lệ riêng. Cắt bỏ cảnh chết: chỉnh ghế, quay ra hỏi đã quay xong chưa.
- Chị Nhạn đứng một mình thì **giữ nền thật**, chỉ tách nền khi ghép cùng b-roll. Căn đúng trung tâm khung, không zoom sát.
- Mặc định dùng clip gốc, giọng chạy nền, ưu tiên đoạn khép miệng. Công cụ nhép miệng chỉ dùng khi Người duyệt cho phép riêng.
- **Luật cứng lipsync:** nguồn **chỉ** là bộ 4 video nói chuẩn trong thư mục Drive `Chị Nhạn nói kịch bản`, khai báo ở mục `lipsync_source` của `config/workspace.example.json`. **Cấm** dùng clip `kb_*` hoặc clip Chị Nhạn khác để lipsync.
- **Cận tay thợ** không lộ mặt người lạ thì được dùng, không cần đúng tay Chị Nhạn. Màu da miếng da phải khớp sản phẩm.
- **Nguồn ngoài** chỉ minh họa kỹ thuật chung: không giới thiệu món đồ trong clip người khác là hàng của nhà. Ghi link, giây, quyền dùng.
- **Chữ trong nguồn:** phụ đề nhỏ sẵn có thì đặt phụ đề của mình đè lên; chữ to ở đầu hoặc cuối thì cắt bỏ đoạn đó; watermark đóng cứng giữa khung suốt bài thì loại. Không xóa, không làm mờ logo.
- **Nét:** nguồn dọc chiều ngắn dưới 480 px thì loại. Clip 1080×1920 phóng không quá 1,2 lần; clip 4K được 1,4–2,0 lần. Kiểm bằng `ffprobe` và mở khung ở cỡ 100%.
- Không túi dáng Birkin hoặc Kelly, không logo hãng, không thẻ giá.

### Bước 4. Dựng
| Mục | Thông số |
|---|---|
| Khung | 1080×1920, 30 fps, tràn khung 9:16, không viền trang trí |
| Clip ngang | Cắt tràn trước. Nền mờ chỉ khi cắt tràn làm mất sản phẩm |
| Phụ đề | `DT Phudu Bold` IN HOA trắng **64–68 px, viền đen 3 px**, tâm y ≈ 78%, một dòng 2–5 từ, không dấu câu, không hộp nền |
| Vùng an toàn | x 80–940; chữ hook và motion ở y 250–1380; phụ đề ở y 1420–1580 |
| Câu hỏi cuối | Chữ vàng `#FFDF00`, giữ dấu "?" |
| Mặt người | Không chữ, không thẻ nào đè từ đỉnh đầu tới cằm |
| Tốc độ clip | 0,8–1,5 lần; điểm vào, ra cách mốc cắt sẵn trong nguồn ≥ 0,15 giây |
| Màu | `eq=saturation=1.07,colorbalance=rs=0.014:rm=0.010:rh=0.020:bh=0.010`. Nguồn tối: `eq=contrast=1.13:saturation=1.30:brightness=-0.01:gamma=1.25` rồi cùng colorbalance; da cháy thì gamma 1.15 |
| Lặp | Không lặp clip trong một video. Ngoại lệ: cảnh thành phẩm cuối được lấy lại cảnh đẹp ở đầu |
| Đuôi | 1–2 giây hình sau chữ cuối |

Chưa có font `DT Phudu` thì dùng `Be Vietnam Pro ExtraBold` (miễn phí, đủ dấu tiếng Việt).

**Thumbnail 3 tầng**, đặt ở **3 khung đầu** video:
- y 0–893: ảnh sản phẩm tràn ngang, nét.
- y 893–1027: dải trắng, đúng một dòng 4–7 từ, cỡ ~82, tâm y = 960.
- y 1027–1920: Chị Nhạn mở mắt, có biểu cảm. Không viền trắng hai bên; cắt đúng tỉ lệ rồi mới phóng.

### Bước 5. Âm thanh
- **Hệ câm:** chỉ giọng và nhạc nền, bỏ hết tiếng clip gốc. ASMR chỉ khi Người duyệt yêu cầu rõ (`ky-thuat-asmr-am-thanh`).
- Nhạc không lời, chọn theo cảm xúc bài, khác 3 video gần nhất. Vào mờ 0,6 giây, ra mờ ≥ 1,8 giây.
- Nhạc thấp hơn giọng **18–22 LU**, tổng **−12,5 ± 0,5 LUFS**, đỉnh thật **≤ −1,5 dBTP** sau khi nén AAC. Lệnh ở mục 4.

### Bước 6. Kiểm, gửi duyệt, lưu
1. Chạy số đo và ảnh lưới ở mục 5. Hỏng kỹ thuật thì sửa, chưa gửi.
2. Mở **New Chat** cho AI chấm. Lỗi rõ thì sửa **đúng một lượt**, không vá nhiều vòng để kéo điểm.
3. Gửi Người duyệt file cuối, thumbnail, điểm và chỗ còn yếu. Chép nguyên văn lời duyệt vào `./du-an/<slug>/duyet.md`.
4. Bản duyệt chép sang `./output/`. Ghi nguồn đã dùng vào danh sách để tính khoảng cách 3 video.

## 4. Mẫu dùng ngay
**Trộn tiếng cho video dài 45 giây**
```bash
ffmpeg -hide_banner -nostats -i voice/voice.mp3 -af ebur128 -f null -     # đọc dòng I: cuối, ví dụ -18.9
ffmpeg -hide_banner -nostats -i assets/nhac.mp3 -af ebur128 -f null -     # ví dụ -17.2
# chỉnh nhạc = LUFS giọng − 20 − LUFS nhạc = −21,7 dB; mốc ra mờ st = 45 − 1,8
ffmpeg -y -v error -i voice/voice.mp3 -stream_loop -1 -i assets/nhac.mp3 -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,apad[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=-21.7dB,afade=t=in:d=0.6,afade=t=out:st=43.2:d=1.8[b];[v][b]amix=inputs=2:duration=shortest:normalize=0[m]" -map "[m]" -t 45 work/tron.wav
ffmpeg -hide_banner -nostats -i work/tron.wav -af loudnorm=I=-12.5:TP=-2:LRA=11:print_format=json -f null -
ffmpeg -y -v error -i work/hinh.mp4 -i work/tron.wav -map 0:v -map 1:a -af "loudnorm=I=-12.5:TP=-2:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true" -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest output/final.mp4
```
**Đưa clip ngang về dọc**
```bash
# cắt tràn, lấy giữa
ffmpeg -y -v error -ss 3 -t 2 -i src/a.mp4 -an -vf "crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920:flags=lanczos,setsar=1,fps=30" work/a.mp4
# nền mờ, chỉ khi cắt tràn làm mất sản phẩm
ffmpeg -y -v error -ss 3 -t 2 -i src/a.mp4 -an -filter_complex "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[n];[b]scale=1080:-2[t];[n][t]overlay=0:(H-h)/2,fps=30" work/a_mo.mp4
```
**Prompt khởi động**
> Đọc nhan-core và skill tuyến <A…>. Kênh: <Nhạn 1/2/3>. Chủ đề: <…>. Lập cho tôi: 3 hook, mạch bài, danh sách hình cần có. Hình nào tôi chưa có thì ghi "thiếu". Chưa viết lời đầy đủ.

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration -of default=nw=1 output/final.mp4
ffmpeg -hide_banner -nostats -i output/final.mp4 -vn -af ebur128=peak=true -f null -
ffmpeg -hide_banner -nostats -i output/final.mp4 -an -vf "blackdetect=d=0.1:pix_th=0.1,freezedetect=n=0.003:d=0.3" -f null -
ffmpeg -y -v error -i output/final.mp4 -vf "fps=2,scale=216:-1,tile=8x15" -frames:v 1 -update 1 qc/luoi.jpg
```
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Khung hình | 1080×1920, 30 fps | Khác |
| Độ to | −12,5 ± 0,5 LUFS, đỉnh ≤ −1,5 dBTP | Ngoài khoảng |
| Khung đen, đứng hình, lóe | Không có | Có |
| Xưng hô | Đúng "Nhạn – bạn / mọi người" | Có "em", "anh chị" |
| Hình khớp lời | Tắt tiếng vẫn hiểu | Hình trang trí, sai công đoạn |
| Chữ | Đủ dấu, không đè mặt | Sai chữ, đè mặt |
| Sạch khung | Không logo, watermark, mặt lạ, giá | Dính một thứ |
| Kết | Khung cuối đứng vững | Cắt giữa động tác, Chị Nhạn quay mặt đi |

Tự kiểm xong mở **1 phiên chat mới**, đưa ảnh lưới, lời đọc và số đo để AI chấm độc lập, rồi mới gửi Người duyệt.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Cắt vụn 16 mảnh từ 1–2 clip giống nhau | Đa dạng công đoạn và cỡ cảnh, tìm thêm nguồn |
| Chữ đè mặt Chị Nhạn | Xem ảnh lưới ở cảnh có mặt, dời chữ lên trên đầu hoặc xuống ngực |
| Lóe một khung ở mối nối | Dời điểm vào, ra cách mốc cắt trong nguồn ≥ 0,15 giây |
| Đuôi AAC vượt đỉnh | Đặt TP −2,0 khi chuẩn hóa để sau nén còn ≤ −1,5 |
| Bìa bị chớp mắt | Lấy ảnh chụp riêng, không lấy khung video |
| Sửa lời sau khi tạo giọng | Quay lại cổng duyệt chữ; không vá giọng từng câu |
