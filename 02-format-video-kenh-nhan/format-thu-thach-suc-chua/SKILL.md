---
name: thu-thach-suc-chua
description: Khuôn dựng video Thử thách sức chứa / Đếm món đồ bỏ vừa túi-ví (nhánh A4.7), 25–40 giây. Dùng để giới thiệu mẫu tồn kho mà không nói thanh lý.
---

# Thử thách sức chứa túi & ví (A4.7)

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** muốn đẩy một mẫu túi, ví (nhất là hàng tồn) bằng cách đố người xem, **không nói "thanh lý"**. Video **25–40 giây**.
- **Kênh:** Nhạn 1, Nhạn 3. Kênh Xưởng dùng được nếu là Hàng Nhà, đổi xưng hô theo kênh đó.
- **Ai dùng:** 1 người + 1 AI bất kỳ. Chấm thì mở **New Chat**.

## 2. Đầu vào cần chuẩn bị
- Đúng mẫu túi theo **mã SKU** trong bảng kho.
- 6–10 món quen thuộc: điện thoại, ví dài, son, chìa khóa, kính, hộp phấn, chai nước nhỏ, sạc dự phòng.
- Quay liền một mạch, máy cố định, thấy cả miệng túi lẫn tay bỏ đồ. Quay thêm: túi khép miệng, đeo lên người.
- Giọng 90–150 chữ, nhạc nền nhịp nhanh vừa.

## 3. Quy trình từng bước
1. **Thử bỏ đồ trước, đếm số thật.** Số trong video là số món bỏ vừa mà túi vẫn khép được.
2. **0–3 giây, hook:** cầm trọn chiếc túi, thấy rõ dáng, không zoom quá to. Đố thẳng: "Nhìn phom gọn thế này, bạn đoán nhét vừa mấy món?"
3. **Thân, mỗi món 1,5–2,5 giây:** bộ đếm `01`, `02`, `03`… tăng khớp đúng lúc món đồ vào túi và lúc giọng đọc.
4. **Món thứ 4–5, níu lại lần nữa:** "Tưởng hết chỗ rồi đúng không? Vẫn còn ngăn phụ."
5. **Kết 4–5 giây:** khép miệng túi hoặc đeo lên người, trọn dáng ≥ 2,5 giây, không phồng xấu. Câu hỏi vàng `#FFDF00`: "Túi đi làm của bạn thường nhét mấy món?"
6. **Bố cục:** bộ đếm to ở y 250–500, sát một bên, x trong 80–940. Phụ đề y 1420–1580, ≤ 30 ký tự mỗi dòng. Footage tràn khung, không viền.
7. **Âm thanh:** giọng + nhạc, 18–22 LU dưới giọng, −12,5 LUFS, đỉnh ≤ −1,5 dBTP.
8. Ghi mã SKU vào thông tin video để gắn hashtag. Tối đa 5 hashtag.

## 4. Mẫu dùng ngay
| Giây | Hình | Bộ đếm | Lời |
|---|---|---|---|
| 0–3 | Cầm trọn túi, xoay nhẹ | ? | "Phom gọn thế này, bạn đoán nhét vừa mấy món?" |
| 3–5 | Điện thoại vào | 01 | "Điện thoại." |
| 5–7 | Ví dài vào | 02 | "Ví dài." |
| 7–9 | Hộp phấn vào | 03 | "Hộp phấn." |
| 9–12 | Mở ngăn phụ | 04 | "Tưởng hết chỗ rồi đúng không? Còn ngăn này." |
| 12–20 | Kính, chìa khóa, son, sạc | 05–08 | đọc tên từng món |
| 20–24 | Khép miệng túi | 08 | "Tám món, túi vẫn khép." |
| 24–29 | Đeo lên người | TÚI BẠN NHÉT MẤY MÓN? | "Túi đi làm của bạn thường nhét mấy món?" |

**Prompt:** *"Túi mã <SKU>, đã thử thật: vừa <n> món gồm <…>. Viết lời theo khuôn, mỗi món tối đa 4 chữ, có câu níu ở món 4 hoặc 5. Không nói giá, không nói thanh lý, không thêm món tôi chưa thử."*

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Số món | Đếm lại trong hình đúng bằng bộ đếm | Lệch một món |
| Bộ đếm | Nhảy đúng lúc món vào túi | Sớm hoặc trễ quá 0,3 giây |
| Cảnh 1 | Thấy trọn dáng túi | Zoom quá to |
| Cuối | Túi khép được, dáng còn đẹp | Phồng, hở miệng |
| SKU | Đúng mẫu, đúng màu suốt video | Lẫn mẫu |
| Sạch | Đồ bỏ vào không lộ thẻ ngân hàng, giấy tờ, logo hãng túi khác | Có |
| Kỹ thuật | 1080×1920, 30 fps, −12,5 ± 0,5 LUFS, không đứng hình | Khác |

Đo: `ffmpeg -hide_banner -nostats -i final.mp4 -vn -af ebur128=peak=true -f null -`. Xong mở **New Chat**, đưa ảnh lưới 2 khung/giây và nhờ AI đếm lại số món.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Cắt giữa lúc bỏ đồ, người xem nghi gian | Giữ trọn động tác, chỉ cắt lúc tay rời túi |
| Món nào cũng đọc dài | Chỉ đọc tên món |
| Phần giữa đều đều | Đưa món to bất ngờ (chai nước) vào vị trí 4–5 |
| Kết bằng túi phồng | Bớt một món, quay lại; con số nhỏ hơn vẫn đẹp hơn |
