---
name: luxury-editorial
description: Quy trình & bộ engine Python dựng video phong cách tạp chí Luxury Editorial (nền footage tối chuyển động mượt 30fps + thẻ thông tin Sáng-trên-Tối + phụ đề karaoke sáng từng từ), rút từ bài mẫu "Ai làm ra tấm da trên chiếc túi hiệu?".
---

# Dựng video tạp chí Luxury Editorial

## 1. Mục tiêu & Khi nào dùng

Ra một video dọc 45–75 giây trông như một bài tạp chí: nền là cảnh thật hạ tối, thông tin nằm trên thẻ sáng, phụ đề sáng dần theo từng từ.

**Dùng khi** đề tài có 3–5 chương rõ ràng, mỗi chương có tên riêng, mốc năm, địa danh hoặc trang web thật. Ví dụ: *4 xưởng thuộc da châu Âu*, *5 loại da đắt nhất*, *Ai đứng sau các thương hiệu túi*.

**Không dùng khi** cả bài chỉ xoay quanh một chiếc túi trong 35–50 giây. Hình sẽ đơn điệu. Bài đó hợp với `nhan-a4-san-pham` hoặc `nhan-a2-kien-thuc` hơn.

**Cách chạy bằng 1 AI:** dán file này cho Claude, ChatGPT hoặc Gemini, kèm lời thoại và danh sách nguyên liệu. AI đọc và chạy được lệnh thì chạy luôn bộ engine. AI chỉ chat được thì nhờ nó điền `work/du_lieu.json`, còn bạn chạy 3 lệnh ở bước 5. Không cài được Python thì dựng tay trên CapCut theo bảng thông số ở mục 3.

## 2. Đầu vào cần chuẩn bị

| Thứ cần có | Để ở đâu trong `./du-an/<slug>/` | Yêu cầu |
|---|---|---|
| Lời thoại đã duyệt | `voice/loi_thoai_chot.txt` | Xưng `Nhạn`, gọi `bạn / mọi người` |
| Giọng đọc | `voice/voice.mp3` | Một file liền, không lẫn nhạc |
| Mốc từng chữ | `voice/words.json` | `[{"text":"Ai","start":0.0,"end":0.2}, …]` |
| Clip nền | `src/footage/*.mp4` | Mỗi chương 1 clip khác bối cảnh, từ 1080p, sạch watermark |
| Ảnh chụp trang web | `src/web/*.png` | Rộng 1280 px, nền sáng, không dính banner cookie |
| Ảnh cận chất liệu | `src/*.jpg` | Rõ vân, sáng |
| Nguồn dữ kiện | `src/NGUON.md` | Mỗi năm, tên, địa danh có 1 link chính hãng |
| Nhạc nền không lời | `assets/nhac.mp3` | Piano hoặc ambient, dài hơn video, có quyền dùng |

Máy cần Python 3.10 trở lên, ffmpeg, và chạy một lần: `pip install opencv-python numpy pillow`.

## 3. Quy trình từng bước

1. **Xác minh dữ kiện.** Lấy năm thành lập, địa danh, dòng da từ website chính hãng rồi ghi vào `src/NGUON.md`. Không tìm được nguồn thì bỏ dữ kiện đó, không ước lượng.
2. **Gom hình.** Mỗi chương một bối cảnh khác hẳn: kiến trúc, xưởng da, cuộn da màu, cận vân da. Nguồn hợp lệ là cảnh tự quay hoặc kho cho phép dùng lại như Pexels.
3. **Chép engine vào dự án.** Từ thư mục cuốn này: `templates/*.py` vào `work/`, `fonts/*` vào `src/fonts/`, `templates/du_lieu_mau.json` thành `work/du_lieu.json`.
4. **Lấy mốc chữ.** Dùng công cụ nhận giọng nói xuất JSON có mốc từng từ (ví dụ Whisper với `--word_timestamps True --output_format json`), rồi ghép với lời đã duyệt:

   ```text
   python -X utf8 work/can_chu.py voice/voice.json voice/loi_thoai_chot.txt voice/words.json
   ```

   Lệnh in ra những chữ máy nghe không khớp. Nghe lại đúng các chỗ đó và sửa mốc trong `words.json` nếu lệch.
5. **Điền `work/du_lieu.json` rồi dựng.** Mốc `luc` của mỗi thẻ là giây mà giọng đọc tới đúng thông tin đó.

   ```text
   python -X utf8 work/build.py --thu     (ảnh thử qc/thu.jpg, xem bố cục trước)
   python -X utf8 work/build.py           (dựng cả bài)
   python -X utf8 work/build.py --mix     (chỉ trộn lại tiếng, không dựng lại hình)
   ```
6. **Kiểm tra máy rồi xem bằng mắt.**

   ```text
   python -X utf8 work/verify.py
   python -X utf8 work/count_flow.py output/final.mp4
   ```

   Mở `qc/sheet12.jpg`, `qc/luoi_2fps.jpg`, rồi xem trọn `output/final.mp4` có tiếng một lượt.

### Thông số hình

| Lớp | Thông số |
|---|---|
| Khung | 1080×1920, 30 fps, H.264, AAC 48 kHz |
| Nền | Độ sáng 0,62–0,75, tối bốn góc, máy đẩy chậm từ 1,02 đến 1,20, hòa cảnh 0,4–0,8 giây |
| Thẻ | Giấy kem `#fff6e3`, chữ nâu `#251910`, viền vàng `#f3cb82` hoặc đồng `#b08244` |
| Tiêu đề | Playfair Display đậm 620, dòng nhấn dùng Italic |
| Phụ đề, nhãn | Be Vietnam Pro Bold, một dòng, tối đa 30 ký tự, sáng dần `#c0b7ac` → `#ffffff` |
| CTA | Be Vietnam Pro ExtraBold, `#FFDF00`, viền đen, to hơn phụ đề, giữ dấu `?` |
| Nhịp thẻ | Cứ 1–2 giây có một thẻ mới, khớp chữ đang đọc |

Có font tiêu đề riêng thì điền đường dẫn vào `font_cta`. Nhiều font trình bày chỉ có chữ in hoa, thử chuỗi "ẦỂỖ ầểỗ" trước khi dùng.

### Thông số tiếng

Cả bài −12,5 LUFS, đỉnh không quá −1,5 dBTP. Nhạc nền thấp hơn giọng 18–22 LU. Mẫu này chỉ có giọng và nhạc, không thêm tiếng "pop" khi chữ hiện.

### Các file trong `templates/`

| File | Việc |
|---|---|
| `du_lieu_mau.json` | Bản điền sẵn 3 chương để thay nội dung |
| `can_chu.py` | Ghép lời đã duyệt với mốc từ máy nhận giọng nói |
| `base.py` | Dựng lớp nền: cắt dọc, hạ sáng, đẩy máy, hòa cảnh, nội suy 30 fps |
| `design.py` | Màu, chữ, thẻ, huy hiệu năm, phụ đề |
| `mix.py` | Trộn giọng với nhạc, chuẩn hóa độ to, ghi số đo vào `work/mix.json` |
| `build.py` | Lệnh dựng chính |
| `verify.py`, `count_flow.py` | Đo thông số, tìm đứng hình và khung lặp |
| `ref_motion.md` | Số đo nhịp của mẫu tham khảo |
| `BRIEF_DUNG_MAU.md`, `BRIEF_SUA_LOI_MAU.md` | Mẫu yêu cầu để dán cho AI |

Máy không có card NVIDIA vẫn chạy được: engine tự chuyển sang `libx264`, chỉ chậm hơn.

## 4. Mẫu / Ví dụ

**Một chương trong `du_lieu.json`:**

```json
{
  "tu": 9.1, "den": 16.76,
  "nhan": "TANNERIES", "ten": "Haas", "dia_danh": "Alsace, Pháp",
  "web": {"anh": "src/web/haas.png", "cat": null, "ten_mien": "<tên miền thật>", "luc": 10.5},
  "huy_hieu": {"tren": "TỪ NĂM", "so": "1842", "duoi": "", "luc": 12.3},
  "van_da": {"anh": "src/van_da_1.jpg", "nhan": "Da bê", "luc": 13.2},
  "the": {"dau": "Chanel", "phu": "Từ năm 2013", "luc": 14.2}
}
```

**Khung lời thoại 55 giây:**

| Đoạn | Giây | Lời mẫu |
|---|---:|---|
| Mở | 0–9 | "Ai làm ra tấm da trên chiếc túi hiệu bạn đang cầm?" |
| Chương 1–3 | 9–34 | "Một. Haas, ở Alsace, có từ năm 1842…" |
| Gom ý | 34–41 | "Bạn để ý không? Hãng túi đi tìm mua cả xưởng thuộc da." |
| Kết | 41–49 | "Nhạn làm đồ da nên hiểu. Logo in lúc nào cũng được. Tấm da tốt thì không in ra được." |
| CTA | 49–55 | "Còn bạn, chọn mua vì tấm da, hay vì cái logo?" |

Dữ kiện trong ví dụ chỉ minh họa cách điền. Bài thật phải kiểm lại từng số.

## 5. Checklist ĐẠT / LOẠI

Mở **New Chat** trên cùng AI, dán mục này, lời đã duyệt, `src/NGUON.md`, kết quả `verify.py` và hai ảnh trong `qc/`. Yêu cầu nó chỉ tìm lỗi, chưa sửa.

- [ ] Mỗi chương một bối cảnh khác nhau.
- [ ] Mọi năm, tên, địa danh trên thẻ có trong `NGUON.md` và đúng lời đọc.
- [ ] Khung đầu đã có hình chuyển động và câu mở, không mờ dần từ đen.
- [ ] Thẻ sáng đọc rõ trên màn hình điện thoại. Phụ đề một dòng, đủ dấu, không bị nút của nền tảng che.
- [ ] `verify.py` báo ĐẠT toàn bộ.
- [ ] Đã xem trọn video có tiếng. Giọng rõ, nhạc không lấn.

**LOẠI ngay nếu có một trong các lỗi:** dữ kiện không nguồn; watermark hoặc logo của kênh khác; biểu tượng nét vẽ kiểu PowerPoint; dáng túi nhái mẫu nổi tiếng; cảnh nền dùng lại cho hai chương; chữ mất dấu.

## 6. Lỗi thường gặp & Cách sửa nhanh

| Lỗi | Sửa |
|---|---|
| Nền giật như 20 fps | Clip nguồn 24/25 fps đang bị nhân khung. Đặt `"noi_suy": true` cho cảnh đó, hoặc lấy đoạn dài hơn để khỏi kéo chậm |
| Tay người có bóng ma | Nội suy chỉ dùng cho cảnh phong cảnh, vật tĩnh. Cảnh có tay thao tác đặt `false` và giữ tốc độ gốc |
| `verify.py` báo đứng hình | Xem đúng giây trong `qc/dung_hinh.txt`. Nền quá phẳng hoặc quá tối thì đổi clip hay tăng `zoom`; clip hết hình thì nới `ra` |
| Chữ web quá nhỏ | Dùng `cat` để lấy đúng vùng cần đọc, rồi đưa ý chính sang thẻ `the` |
| Thẻ hiện sớm hơn lời | Lấy `luc` theo `start` của đúng chữ đó trong `words.json` |
| Phụ đề ngắt sai cụm | Điền `ngat_dong`, mỗi phần tử là một dòng tối đa 30 ký tự |
| Mẫu trang web dính banner | Đóng banner, chụp lại. Không xóa mờ lem nhem |
| Chỉ sai độ to nhạc | Sửa `nhac_thap_hon_giong_db`, chạy `build.py --mix` |
