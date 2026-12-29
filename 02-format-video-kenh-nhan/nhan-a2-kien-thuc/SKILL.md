---
name: vpc-nhan-a2
description: >
  Tuyến A2 (Kiến thức) của kênh Chị Nhạn: video kiến thức đồ da 60–120 s (được thử bản ~40 s), hình theo từng câu, mở bằng Visual Hook 3 s,
  chèn 2 đoạn showcase ngắn, không bán lộ. Đọc kèm nhan-core (luật chung). Không dùng cho Xưởng/A3/A4.
---

# Nhạn A2: kiến thức

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** làm video giải thích một điều người trong nghề mới biết. **60–120 giây**, được thử bản ~40 giây.
- **Kênh:** Nhạn 1, Nhạn 2, Nhạn 3. Người xem mục tiêu 30–40 tuổi: nhịp vừa phải, chữ đủ to, hiệu ứng tinh tế.
- **Ai dùng:** 1 người + 1 AI bất kỳ. Chấm lời, chấm video thì mở **New Chat**.
- Có khuôn riêng: A2.7 dùng ngăn 01; A2.8 dùng `format-cham-diem-vong-thu`; A2.9 dùng `format-luxury-editorial`. File này dùng cho A2.1–A2.6.

## 2. Đầu vào cần chuẩn bị
- Lời đã duyệt, viết theo `nhan-content`; số liệu có nguồn trong `so_lieu_nguon.md`.
- `voice/voice.mp3` và `voice/words.json`.
- Footage ≥ 720p **thật**, ưu tiên 4K; mỗi câu ít nhất một hình đúng nghĩa.
- 2–4 clip hoặc ảnh thành phẩm thật của nhà cho hai đoạn showcase.
- Ảnh Chị Nhạn mở mắt, cười, để làm bìa.

## 3. Quy trình từng bước

### Bước 1. Visual Hook 0–3 giây (bắt buộc)
- **Không** có Chị Nhạn đứng nói hoặc cười. Mở bằng hình, chuyển động hoặc tương phản khiến người xem muốn biết tiếp.
- Bốn công thức đã dùng được:
  1. Cận cực gần một vật lạ rồi mới lộ bối cảnh (mắt, hàm cá sấu → vảy da).
  2. Toàn cảnh lạ mắt (bể thuộc da nhìn từ trên) → cận thao tác khó đoán.
  3. Dụng cụ đo, cận mặt số + câu phủ định điều người xem tưởng.
  4. Chia đôi đối lập (máy may trên / khâu tay dưới).
- 1–3 cảnh, mỗi cảnh 0,8–1,5 giây, luôn chuyển động (đẩy vào 8–25%), cắt thẳng.
- Chữ hook vàng to, 2 dòng, ≤ 4 chữ mỗi dòng, hiện từ 0,1 giây tới hết giây 3. Không hứa điều bài không trả lời.

### Bước 2. Thân bài: mỗi câu một hình đúng nghĩa
- Nhịp 1,5–2,5 giây mỗi cảnh. Bỏ cảnh trang trí. Quy trình phải đúng thứ tự. Mặc định cắt thẳng.
- **Chị Nhạn:** không bắt buộc có mặt. Được dùng cảnh ngồi nói trước máy, chiếm khoảng 15–25% thời lượng, mỗi cảnh nói toàn khung **≤ 3 giây**. Dài hơn thì chia đôi: tư liệu ở trên, Chị Nhạn ở dưới, đường chia y 780–850, dải mờ 120–180 px (`ky-thuat-motion-do-hoa`).
- **Không dùng** cảnh đứng cười yên nhìn máy, cảnh mấp máy miệng, cảnh tạo dáng cầm túi.
- Mặc định clip gốc, giọng chạy nền, ưu tiên đoạn khép miệng. Nhép miệng chỉ khi Người duyệt cho phép: mỗi lượt một câu liền hơi, không gộp hai câu. Nguồn lipsync **chỉ** là bộ 4 video nói chuẩn ở mục `lipsync_source` của `config/workspace.example.json`; cấm clip `kb_*` và mọi clip khác.
- Clip ngang ưu tiên cắt tràn khung. Nguồn dính logo thì bỏ luôn cảnh đó.

### Bước 3. Nhấn ý bằng chữ và motion
- **≤ 3 motion mỗi video**, mật độ ≤ 1 cái mỗi 8–10 giây, tính chung cả thẻ số liệu. Chỉ đặt khi giọng đang nói đúng ý đó, số lấy từ lời đã duyệt.
- Chữ vàng nhấn hiện tối thiểu 1,2 giây, vào ra mượt, không đè mặt.
- Không ghi nguồn lên hình; nguồn nằm trong `so_lieu_nguon.md`.
- Ảnh cắt nền đặt lệch một góc, rộng 380–440 px, mũi tên trỏ đúng chi tiết. Nền đã là sản phẩm đó thì không dán thêm.
- Meme không có chỉ tiêu, có thể bằng 0. Chỉ chèn ở con số gây sốc hoặc cú hụt hẫng, ≤ 2,6 giây, không hai meme liền nhau.
- Sau thẻ đồ họa, vào cảnh thật bằng mờ nhẹ 0,2 giây.

### Bước 4. Hai đoạn showcase
- **Một ở giữa, một ở gần cuối** (trước câu hỏi). Mỗi đoạn 2–3 giây, 1–2 cảnh, thay vào chỗ cảnh chế tác, không đổi lời.
- Chỉ dùng sản phẩm thật của nhà: nét, đứng yên hoặc xoay chậm; không thẻ treo, không logo, không dáng Birkin hoặc Kelly.
- Sản phẩm hợp câu đang đọc. Đang nói da thuộc thực vật thì không chiếu món da khác như thể là nó.
- Không giá, không khuyến mãi, không lời mời mua.

### Bước 5. Kết, bìa, âm thanh
- Câu hỏi cuối chữ vàng `#FFDF00`, giữ dấu "?". Tổng dài = chữ cuối + 0,6–0,8 giây, khung cuối đứng vững.
- Bìa 3 tầng theo `nhan-core`: trên là sản phẩm nét, dưới là Chị Nhạn mở mắt cười.
- Hệ câm, nhạc thấp hơn giọng 18–22 LU, −12,5 LUFS, đỉnh ≤ −1,5 dBTP (lệnh trộn ở `nhan-core`, mục 4).

## 4. Mẫu dùng ngay
**A2.3 "Túi dính mưa, đừng sấy", khung 60 giây**
| Giây | Lời (ý) | Hình | Loại |
|---|---|---|---|
| 0–3 | "Túi ướt mà đem sấy là hỏng." | Giọt nước rơi lên da, cận; máy sấy đưa vào | Hook |
| 3–10 | Bạn khách làm ướt túi mới, sấy ngay | Tay lau túi, da nhăn | Người cụ thể |
| 10–25 | Vì sao nóng làm da khô cứng | Hai miếng da: để khô tự nhiên / hơ nóng | Phép thử quay thật |
| 25–28 | (giọng vẫn chạy) | Túi nhà đứng yên, ánh sáng đẹp | Showcase 1 |
| 28–48 | Ba việc nên làm | Thấm khăn → nhồi giấy → để chỗ thoáng, thẻ 1-2-3 | Motion |
| 48–52 | Tóm một câu | Túi nhà xoay chậm | Showcase 2 |
| 52–60 | "Túi của bạn từng dính mưa chưa?" | Chị Nhạn, chữ vàng | CTA |

Số liệu và phép thử trong bảng phải do xưởng làm thật trước khi viết lời.

**Bảng cảnh giao cho AI dựng:** `giây | cụm lời | file | giây vào | cắt khung | màu | ghi chú`

**Prompt:** *"Đây là lời đã duyệt, words.json và danh sách footage có mô tả. Lập bảng cảnh A2: hook 3 giây không mặt người, mỗi câu một hình, 2 đoạn showcase, tối đa 3 motion. Cụm nào hình chỉ gần đúng thì ghi 'gần đúng' để tôi thay."*

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| 0–3 giây | Hình lạ, có chuyển động, không mặt Chị Nhạn | Cảnh đứng cười, lời chào |
| Hình khớp lời | Từng câu đúng vật, đúng công đoạn, đúng màu da | Cảnh trang trí |
| Footage | Nét khi xem 100%, trọn chủ thể | Mờ dù số đo kỹ thuật đạt |
| Showcase | Đủ 2 đoạn, đúng chỗ, hàng nhà | Thiếu, hoặc đặt trong 3 giây đầu |
| Nguồn lipsync (nếu có) | Đúng 1 trong 4 video chuẩn | Clip `kb_*` hoặc clip khác |
| Motion | ≤ 3, đúng lúc giọng nói | Thẻ đè mặt hoặc đè phụ đề |
| Không bán lộ | Không giá, không mời mua | Có |
| Kỹ thuật | 1080×1920, 30 fps, −12,5 ± 0,5 LUFS, không đứng hình | Khác |

Lệnh đo và ảnh lưới: `nhan-core`, mục 5. Sau đó mở **New Chat**, đưa ảnh lưới, lời và số đo để AI chấm trước khi gửi Người duyệt.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Đo kỹ thuật đạt mà hình vẫn mờ | Mở từng cảnh ở cỡ 100%, thay nguồn, đừng làm nét bằng bộ lọc |
| Phụ đề vắt qua điểm cắt | Dời điểm cắt vào khe nghỉ |
| Khung cuối Chị Nhạn quay mặt đi | Chọn đoạn kết thúc khi tay đang làm đều hoặc sản phẩm đứng yên |
| Thẻ số liệu cắt cụt sang cảnh thật | Thêm mờ nhẹ 0,2 giây |
| Ảnh minh họa (giấy tờ, chứng nhận) không rõ quyền | Dùng ảnh cơ quan nhà nước hoặc phạm vi công cộng, ghi giấy phép, hỏi Người duyệt |
| Túi trên bìa giống dáng Birkin | Đổi sang mẫu túi hộp hoặc túi đeo của nhà |
