# Mẫu yêu cầu dựng video Luxury Editorial

Điền chỗ trong ngoặc nhọn, rồi dán cùng `SKILL.md` cho AI. Dùng được với một AI duy nhất.

---

Bạn dựng trọn video này. Lời, giọng và nguồn đã chốt, không sửa chữ.

**Dự án:** `./du-an/<slug>/`. Chỉ ghi file trong thư mục này.
**Kênh:** <tên kênh trong config/workspace.example.json>
**Đề tài:** <một câu>

## 1. Đầu vào

- Lời đã duyệt: `voice/loi_thoai_chot.txt`. Giọng: `voice/voice.mp3`, dài <…> giây. Mốc chữ: `voice/words.json`.
- Mốc chính: mở bài 0–<…>, chương 1 từ <…>, chương 2 từ <…>, chương 3 từ <…>, gom ý <…>, kết <…>, CTA <…>.
- Dữ kiện và link: `src/NGUON.md`. Trên thẻ chỉ dùng dữ kiện có trong file này.
- Clip nền: <chương → file, ghi rõ đoạn sạch dùng được>.
- Ảnh web, ảnh cận da, nhạc, font: <đường dẫn trong dự án>.

## 2. Hình phải đạt

- Mỗi chương một bối cảnh khác hẳn nhau. Nền hạ tối, thẻ thông tin sáng.
- Hai giây đầu có chuyển động và câu mở. Không ảnh tĩnh, không mờ dần từ đen.
- Mỗi thẻ hiện đúng lúc giọng đọc tới thông tin đó.
- Chỉ dùng font có đủ dấu tiếng Việt. Không vẽ biểu tượng nét kiểu PowerPoint.
- Không để lộ watermark, logo kênh khác hay dáng túi nhái mẫu nổi tiếng.

## 3. Thông số

- 1080×1920, 30 fps, H.264, AAC 48 kHz.
- Phụ đề đủ lời, một dòng, tối đa 30 ký tự, sáng dần từng từ.
- CTA là câu hỏi, chữ vàng `#FFDF00`, viền đen, to hơn phụ đề.
- Cả bài −12,5 LUFS, đỉnh không quá −1,5 dBTP, nhạc thấp hơn giọng 18–22 LU.

## 4. Trả kết quả

1. `output/final.mp4` và `output/thumbnail.png`.
2. Kết quả `work/verify.py`, kèm `qc/sheet12.jpg`.
3. Những chỗ bạn còn chưa ưng, ghi đúng giây.

Chưa xem được hình hoặc chưa nghe được tiếng thì nói rõ, không ghi là đã kiểm.
