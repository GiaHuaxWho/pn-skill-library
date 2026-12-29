---
name: media-voice
description: Tạo giọng, lấy giờ từng từ, tìm và lọc footage, chuẩn bị cảnh chị Nhạn nói cho video A2.7. Chỉ dùng SAU khi người duyệt đã duyệt chữ.
---

# MEDIA-VOICE: giọng và hình

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** Cổng 1 (duyệt chữ) đã mở, có nguyên văn lời duyệt trong `duyet.md`. Chưa duyệt thì chưa tạo giọng.
- **Kết quả:** giọng đọc, giờ từng từ, bảng cảnh, footage đã lọc.
- **Ai dùng:** 1 người + 1 AI. AI lập bảng và viết lệnh; bạn nghe, nhìn và quyết.

**Cách chạy bằng 1 AI:** mở một phiên làm việc, dùng tiếp cho `a2-06-edit-video`. AI không xem được video thì gửi ảnh lưới (Bước 4).

## 2. Đầu vào cần chuẩn bị
- `voice/loi_thoai_chot.txt`: lời đã duyệt, đúng từng chữ.
- Giọng: dịch vụ TTS bất kỳ hoặc thu người thật. `voice_id` và tốc độ (`1.1`) lấy từ `workspace.json`.
- Footage dọc `1080×1920` hoặc ngang 4K; clip chị Nhạn; ảnh hoặc clip thành phẩm Hàng Nhà.
- `ffmpeg`, `ffprobe`; `whisper` (`pip install openai-whisper`) hoặc phụ đề tự động của CapCut / Premiere.

## 3. Quy trình từng bước

### Bước 1. Giọng
1. Dán lời chốt vào TTS, tốc độ 1,1, lưu `voice/voice.mp3`. **Mỗi lần tạo tốn một lần credit**: mạng đứt thì xem lịch sử tác vụ trước, đừng bấm tạo lại ngay.
2. Nghe hết một lượt. Tên hãng đọc sai thì viết phiên âm **trong ô gửi TTS**, giữ nguyên `loi_thoai_chot.txt`.
3. Lấy giờ từng từ:
```bash
whisper voice/voice.mp3 --model small --language vi --word_timestamps True --output_format all --output_dir voice
```
Windows lỗi chữ tiếng Việt thì đặt `PYTHONUTF8=1` trước. Không dùng model `tiny`. Kết quả `.json` có giờ từng từ; chữ nào Whisper nghe sai thì sửa theo lời chốt, giữ nguyên mốc giờ. Lưu thành `voice/words.json`, dạng `[{"text": "da", "start": 0.12, "end": 0.31}, …]`.

### Bước 2. Bảng cần hình
Chia lời thành cụm **2–5 từ**. Mỗi cụm một dòng: giây, lời, **hình phải cho thấy gì khi tắt tiếng**, nguồn.

### Bước 3. Tìm hình, theo thứ tự
1. Hàng nhà: cảnh thành phẩm. Kiểm mẫu túi không gần giống kiểu đang kể.
2. Clip chị Nhạn.
3. Kho b-roll cắt sẵn (`broll_dir`).
4. Nguồn ngoài: kho miễn phí như Mixkit, Pexels trước. YouTube chỉ khi Người duyệt cho phép ở đúng video này: cắt 1,5–2,5 giây, tắt tiếng, không watermark, ghi link và giây vào `script/so_lieu_nguon.md`.

Kiểm độ phân giải thật, đừng tin nhãn:
```bash
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 src/clip.mp4
```

### Bước 4. Lọc từng đoạn
```bash
ffmpeg -y -v error -ss 12 -t 4 -i src/clip.mp4 -vf "fps=3,scale=360:-1,tile=4x3" -frames:v 1 -update 1 qc/ung_vien_01.jpg
```
Mỗi cụm lời chuẩn bị ít nhất 2 ứng viên. Mở ảnh ra **nhìn**, loại khi:
- Phóng 100% thấy mềm, vỡ hoặc rung.
- Có logo hãng, watermark, chữ nước ngoài, mặt người lạ, túi dáng Birkin hoặc Kelly, thẻ giá.
- Vật chính bị cắt cụt hoặc không nhận ra khi tắt tiếng.
- Trùng nghĩa trên chữ mà sai trên hình: lời "đều tăm tắp" đặt lên tấm da nhăn.
- Nguồn có điểm cắt giữa đoạn định lấy.
- Cùng một nguồn dùng lại cách nhau dưới 3 giây.

### Bước 5. Cảnh chị Nhạn nói
3–5 lượt, tổng khoảng một phần tư video, theo các câu có `host_speaks`. Chọn một cách:
- **Cách A, quay thật (nên dùng):** chị Nhạn đọc đúng câu đó trước máy, nhìn thẳng, tay yên. Một bộ đồ, một phông cho cả video.
- **Cách B, clip có sẵn, giọng chạy nền:** chọn đoạn khép miệng hoặc đang nhìn xuống việc. Không dùng đoạn miệng đang nói chuyện khác.
- **Cách C, công cụ nhép miệng (lipsync):** chỉ khi Người duyệt cho phép và đã biết số credit. Mỗi lượt đúng một câu liền hơi, 2–5 giây, không gộp hai câu. Giữ nguyên tiếng của clip nguồn khi đưa vào công cụ.

**Luật cứng về nguồn lipsync:** chỉ được dùng đúng **bộ 4 video nói chuẩn** trong thư mục Drive `Chị Nhạn nói kịch bản`. Link và tên 4 file nằm ở mục `lipsync_source` của `config/workspace.example.json`. **Cấm** dùng clip `kb_*` hoặc bất kỳ clip nào khác của Chị Nhạn để lipsync. Không mở được thư mục thì dùng cách A hoặc B, không lấy clip khác thay.

Soi miệng bằng dải ảnh 8 khung/giây: `ffmpeg -y -v error -i work/nhan_1.mp4 -vf "fps=8,scale=270:-1,tile=8x5" -frames:v 1 -update 1 qc/mieng_1.jpg`. Miệng mở ở nguyên âm, khép ở chỗ nghỉ. Lệch thì đổi clip nguồn, đừng gửi lại y nguyên.

## 4. Mẫu dùng ngay
| Giây | Cụm lời | Hình khi tắt tiếng | File, giây vào | Khung | Trạng thái |
|---|---|---|---|---|---|
| 0,00–0,90 | da đan thế này | Cận mặt da đan, tay kéo mép | `src/dan01.mp4` 3,2 | cắt tràn | có |
| 0,90–2,40 | có chắc hơn da nguyên tấm không | Hai miếng da cạnh nhau | `src/tam02.mp4` 0,5 | cắt tràn | có |
| 2,40–4,60 | câu đó từng bị đem ra cãi | Chị Nhạn nói | `work/nhan_1.mp4` | giữ nguyên | có |
| 18,3–19,6 | dán mép ép phẳng | Tay ép mép da | | | **thiếu** |

**Prompt:** *"Đây là words.json và lời chốt. Chia cụm 2–5 từ, lập bảng cảnh như mẫu. Cột hình tả thứ nhìn thấy được, không tả cảm xúc. Cụm nào tôi chưa có footage thì ghi 'thiếu'."*

**Bàn giao cho bước dựng:** `voice.mp3`, `words.json`, bảng cảnh, clip chị Nhạn, `so_lieu_nguon.md`, danh sách cụm **chưa có hình đúng**. Nói thẳng chỗ thiếu, đừng lấp bằng cảnh gần đúng.

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
Mở **New Chat** trên cùng AI, dán bảng cảnh, lời chốt, `words.json` và ảnh lưới của từng clip. Yêu cầu nó tìm cụm nào hình không đúng nghĩa, chưa sửa.

| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Lời duyệt | Có nguyên văn trong `duyet.md` | Chưa có |
| Giọng | Đủ chữ, tên riêng đúng | Nuốt chữ, đọc sai tên |
| Giờ từng từ | Số từ bằng lời chốt | Lệch số từ |
| Footage | Ngắn nhất 1080 điểm ảnh sau khi cắt dọc, phóng không quá 1,2 lần | Mờ khi xem 100% |
| Nguồn lipsync (nếu có) | Đúng 1 trong 4 video ở `lipsync_source` | Clip `kb_*` hoặc clip khác |
| Mỗi cụm | Có hình đúng nghĩa hoặc ghi "thiếu" | Hình gần đúng mà không ghi |
| Nguồn ngoài | Có link, giây, quyền dùng | Không ghi nguồn |

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Clip gắn nhãn 4K nhưng mờ | `ffprobe` rồi phóng 100% xem khung thật |
| TTS nuốt "Nhưng" đầu câu | Đổi thành "Thế nhưng," từ lúc viết |
| Miệng đứng yên khi nhép | Chọn đoạn đang nói liền mạch, còn tiếng, trong 4 video chuẩn |
| Khựng ở giữa hai câu | Mỗi lượt chị Nhạn chỉ nói một câu, rồi cắt sang hình |
| Hai cảnh cùng một góc | Đổi nguồn, không chỉ đổi giây |
