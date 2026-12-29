---
name: plan
description: Lập kế hoạch và điều phối một video A2.7 (chuyện thương hiệu đồ da), từ chọn chủ đề, ghi job_spec, đo video mẫu tới hai cổng duyệt. Dùng khi có chủ đề hoặc video mẫu mới, hoặc khi người duyệt trả bài.
---

# PLAN: lập kế hoạch và giữ hai cổng duyệt

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** bắt đầu một video thương hiệu A2.7 (40–90 giây, dọc 9:16), hoặc khi video bị trả và cần biết sửa ở bước nào.
- **Ai dùng:** 1 người + 1 AI bất kỳ (Claude, ChatGPT/Codex hoặc Gemini).
- **Việc của bước này:** chọn chủ đề, chốt câu hỏi chính, đo video mẫu, giữ hai cổng duyệt. Không viết lời, không dựng, không tự chấm.

### Cách chạy bằng 1 AI
| Phiên chat | Làm các bước | Đưa gì vào |
|---|---|---|
| Phiên 1 (viết) | `a2-01-plan` → `a2-02-research` → `a2-03-script` | Chủ đề, video mẫu |
| **New Chat** (chấm lời) | `a2-04-qc-script` | Chỉ `research.md`, lời nháp, `script_vN.json` |
| Phiên 2 (làm) | `a2-05-media-voice` → `a2-06-edit-video` | Lời đã duyệt, footage |
| **New Chat** (chấm video) | `a2-07-qc-video-vck` | Chỉ video hoặc ảnh lưới, số đo, lời đã duyệt |

Không cần tài khoản AI thứ hai. New Chat chấm khách quan hơn vì không biết người viết đã biện minh những gì.

## 2. Đầu vào cần chuẩn bị
- Chủ đề hoặc tên thương hiệu cần kể.
- Một video mẫu được Người duyệt chọn (nếu có).
- `config/workspace.example.json` đã sao chép thành `workspace.json` và điền thông tin máy mình.
- Danh sách video đã làm (Google Sheets, hoặc file liệt kê tiêu đề + câu hỏi chính) để kiểm trùng.

## 3. Quy trình từng bước

### Bước 1. Tạo thư mục dự án
`<slug>` là tên không dấu, nối bằng gạch ngang, ví dụ `da-dan-co-chac-hon`.
```
du-an/<slug>/
├─ plan/job_spec.json      câu hỏi, mục tiêu, số đo mẫu
├─ research/research.md    nguồn và ý dùng được
├─ script/                 lời nháp, script_vN.json, qc_script.json
├─ voice/                  loi_thoai_chot.txt, voice.mp3, words.json
├─ src/                    footage gốc
├─ work/                   file dựng
├─ qc/                     ảnh lưới, số đo, bảng điểm
├─ output/                 final.mp4, thumbnail.png
└─ duyet.md                nguyên văn lời duyệt và lời trả
```

### Bước 2. Đo video mẫu
```bash
ffprobe -v error -show_entries format=duration -of default=nw=1 mau.mp4
ffmpeg -hide_banner -nostats -i mau.mp4 -an -vf "select='gt(scene,0.25)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*" > plan/mau_diem_cat.txt
ffmpeg -y -v error -i mau.mp4 -vf "fps=2,scale=216:-1,tile=8x10" -frames:v 1 -update 1 plan/mau_luoi.jpg
```
PowerShell không có `grep`: bỏ đoạn sau dấu `|` và đọc các dòng `pts_time` trong kết quả.
Ghi vào job_spec: số cảnh, độ dài cảnh ở giữa (trung vị), giây chị Nhạn hoặc chủ kênh xuất hiện lần đầu, tỉ lệ thời gian có mặt, kiểu khung hay dùng. Không có mẫu thì dùng số ở `a2-06-edit-video/references/nhip-video-mau.md`.

### Bước 3. Chọn chủ đề
Nhận khi đủ cả bốn:
- Có một câu hỏi người mua túi thật sự thắc mắc.
- Có ít nhất một nguồn gốc mở được: hồ sơ tòa, cơ quan nhãn hiệu, báo cáo công ty, phỏng vấn trực tiếp.
- Có cú lật: điều nhiều người tin khác với điều nguồn nói.
- Hình kiếm được mà không cần media của hãng.

### Bước 4. Kiểm trùng
So theo **câu hỏi, insight, cơ chế, ví dụ, CTA**. Cùng hãng chưa phải là trùng. Đổi tiêu đề không làm hết trùng.

### Bước 5. Hai cổng duyệt
- **Cổng 1 (chữ):** gửi Người duyệt lời đọc **kèm bảng hình**. Có câu đồng ý mới tạo giọng.
- **Cổng 2 (video):** gửi file cuối kèm điểm và các chỗ còn yếu. Có câu đồng ý mới đăng.
- Chép nguyên văn câu trả lời vào `duyet.md`. Im lặng không phải là đồng ý. AI không tự mở cổng.

### Bước 6. Khi bị trả
1. Chép nguyên văn lời chê vào `duyet.md`.
2. Mở đúng giây bị nêu, tìm **nguyên nhân chung**, rồi soát cả video xem chỗ nào mắc cùng lỗi.
3. Quay về đúng bước gây lỗi (lời, nguồn hình hay dựng). Sửa xong chấm lại từ đầu trong New Chat, gửi lại và nói rõ đã sửa gì.
4. Bị trả hai lần cùng một ý thì đổi cách làm, không chỉnh thêm.

## 4. Mẫu dùng ngay
**`plan/job_spec.json`**
```json
{
  "job_id": "da-dan-co-chac-hon",
  "channel": "nhan-3",
  "topic": "Kiểu da đan chéo của một nhà mốt Ý",
  "main_question": "Da đan có chắc hơn da nguyên tấm không?",
  "goal": "Gỡ một hiểu lầm, mời kể chuyện của họ",
  "cam": ["giá của xưởng", "so túi nhà với túi hãng"],
  "video_mau": {"file": "mau.mp4", "so_canh": 45, "trung_vi_giay": 1.0, "chu_kenh_vao_giay": 2.5, "ti_le_co_mat": 0.25},
  "da_kiem_trung": true
}
```
**`duyet.md`**
```
| Cổng | Ngày giờ | Người duyệt | Kết quả | Bản | Nguyên văn |
|---|---|---|---|---|---|
| 1 chữ | 2026-01-05 10:20 | Leader | DUYỆT | v4 | "Ok lời này, làm giọng đi" |
```
**Prompt mở đầu**
> Đọc SKILL.md này. Chủ đề: <…>. Hãy đề xuất 3 câu hỏi chính, mỗi câu kèm cú lật dự kiến và nguồn gốc có thể mở được. Chưa viết lời. Chỗ nào chưa chắc thì ghi "cần kiểm".

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Câu hỏi chính | Một câu, hẹp, trả lời được | Nhiều câu gộp, hoặc quá rộng |
| Nguồn gốc | Mở được ít nhất một | Chỉ có blog hoặc bài chép lại |
| Kiểm trùng | Đã so đủ 5 mặt | Chỉ so tiêu đề |
| Hình | Kể ra được 5 hình thật cần dùng | Phải lấy media của hãng mới kể được |
| Cổng duyệt | Có nguyên văn lời duyệt trong `duyet.md` | Tự suy ra là đã duyệt |

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Chủ đề rộng ("Lịch sử một nhà mốt") | Thu về một câu hỏi người mua túi hay cãi nhau |
| Viết và chấm trong cùng một phiên, điểm nào cũng cao | Mở New Chat, chỉ dán bài và nguồn |
| Người duyệt nêu một ví dụ, chỉ sửa đúng chỗ đó | Tìm nguyên nhân chung, soát cả bài |
| Vá ba bốn vòng vẫn bị trả | Đổi góc kể hoặc đổi nguồn hình |
