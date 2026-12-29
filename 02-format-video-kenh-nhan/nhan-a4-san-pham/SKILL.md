---
name: vpc-nhan-a4
description: >
  Tuyến A4 (Chuyển đổi) của kênh Chị Nhạn: video showcase sản phẩm Hàng Nhà, bán nhẹ, 30–45 s, kết bằng thành phẩm.
  Đọc kèm nhan-core. Không dùng cho Xưởng/A2/A3.
---

# Nhạn A4: showcase, bán nhẹ

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** cần giới thiệu hoặc đẩy tồn một mẫu túi, ví. **30–45 giây**, trần 47 giây.
- **Kênh:** Nhạn 1, và Nhạn 3 khi kế hoạch có.
- **Ai dùng:** 1 người + 1 AI bất kỳ. Chấm thì mở **New Chat**.
- Có khuôn riêng: A4.3 dùng `format-phoi-do-theo-tui`; A4.7 dùng `format-thu-thach-suc-chua`.
- **KPI:** 1 video chỉ đăng và tính KPI một lần ở một kênh. Đẩy cùng mã SKU ở kênh khác thì làm video khác hẳn.

## 2. Đầu vào cần chuẩn bị
- **Mã SKU và chất liệu đúng theo bảng kho.** Nhìn ảnh mà đoán loại da rất dễ sai (da dập vân dễ bị gọi nhầm là da thật của con vật đó).
- Ảnh và clip thật của đúng mẫu đó: trọn dáng, cận khóa, cận mép, mở miệng túi, đeo lên người.
- **2–3 cảnh Chị Nhạn làm thật.**
- Lời 120–180 chữ đã duyệt, giọng đọc, nhạc nền.

## 3. Quy trình từng bước
1. **Kiểm mẫu:** mở từng clip xem có đúng SKU, đúng màu không. Thư mục nguồn hay lẫn mẫu.
2. **Chọn 3 chi tiết đáng chú ý** nhìn thấy được. Mỗi chi tiết một câu, một hình.
3. **Hook 0–3 giây:** món đồ đang chuyển động + câu hỏi hoặc tình huống. Không chào.
4. **Thân 3–32 giây:** chi tiết 1 → chi tiết 2 → tình huống dùng → chi tiết 3. Xen 2–3 cảnh Chị Nhạn làm thật, mỗi cảnh ≥ 1,3 giây. Không cảnh tạo dáng nhìn máy.
5. **Bán nhẹ, đúng một câu:** "Nhạn nhận làm thêm…" hoặc "Bạn muốn đổi màu, Nhạn làm được". Không giá, không khuyến mãi, không "thanh lý", không "mua ngay".
6. **Kết 4–5 giây:** cảnh thành phẩm đẹp nhất, trọn dáng, đứng vững ≥ 2,5 giây, kèm câu hỏi chữ vàng. Không có cảnh khác thì được lấy lại cảnh đẹp ở đầu; đây là ngoại lệ duy nhất cho luật không lặp.
7. **Dùng nguồn ngoài** chỉ cho cảnh kỹ thuật chung, một nguồn xuyên suốt, đúng trình tự công đoạn. Thành phẩm luôn là hàng nhà.
8. **Âm thanh, phụ đề, màu, bìa** theo `nhan-core`: −12,5 LUFS, nhạc thấp hơn giọng 18–22 LU.
9. **Ghi mã SKU** vào thông tin video để gắn hashtag và đối chiếu tồn kho. Tối đa 5 hashtag.

Sản phẩm theo nhân vật hoạt hình, trò chơi: chỉ trầm trồ đẹp, dễ thương, hợp làm quà. Không kể cốt truyện sâu, và Người duyệt đọc lời trước khi tạo giọng.

## 4. Mẫu dùng ngay
**A4.1, 36 giây**
| Giây | Hình | Lời |
|---|---|---|
| 0–3 | Tay mở nắp túi, cận khóa | "Túi đi làm mà mở một tay được, bạn có cần không?" |
| 3–10 | Đóng mở khóa hai lần | "Khóa này Nhạn chọn loại hít, một tay là đóng." |
| 10–18 | Nhạn sơn cạnh, cận mép | "Mép túi Nhạn sơn rồi mài, sờ không gợn." |
| 18–26 | Bỏ máy tính bảng, ví, bình nước | "Ngăn trong đủ cho một ngày đi làm." |
| 26–31 | Nhạn khâu quai | "Bạn thích màu khác, Nhạn nhận làm thêm." |
| 31–36 | Túi đứng yên, trọn dáng | "Túi đi làm của bạn, bạn cần nhất điều gì?" |

Chỉ giữ câu nào clip của đúng mẫu đó cho thấy được.

**Caption:** dòng đầu là câu hỏi ngắn, lời thoại để bên dưới.

**`thong_tin.json`**
```json
{"title": "Túi đi làm mở một tay", "channel": "nhan-1", "axis_5a": "A4", "ma_huong": "A4.1", "product_code": "<MÃ SKU>", "caption_hook": "Túi đi làm mà mở một tay được, bạn có cần không?"}
```

**Prompt:** *"Mẫu <SKU>, chất liệu theo kho: <…>. Clip đang có: <mô tả từng clip>. Chọn 3 chi tiết nhìn thấy được, lập bảng giây | hình | lời, tổng 30–45 giây. Không thêm thông tin tôi chưa đưa."*

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| SKU | Mọi cảnh thành phẩm đúng mẫu, đúng màu | Lẫn mẫu khác |
| Chất liệu | Khớp bảng kho | Đoán theo ảnh |
| Thời lượng | 30–45 giây | Trên 47 giây |
| Chị Nhạn | 2–3 cảnh làm thật | Thiếu |
| Bán | Một câu nhẹ | Giá, khuyến mãi, thúc mua |
| Kết | Thành phẩm trọn dáng ≥ 2,5 giây | Kết ở cảnh chế tác |
| Sạch | Không Birkin/Kelly, logo, thẻ giá | Có |
| Kỹ thuật | Đạt bảng đo ở `nhan-core`, mục 5 | Khác |

Mở **New Chat**, đưa ảnh lưới, lời và chất liệu theo kho để AI soi trước khi gửi Người duyệt.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Gọi da dập vân là da cá sấu | Tra bảng kho, sửa lời trước khi tạo giọng |
| Cảnh 1 zoom to mất dáng túi | Lùi ra thấy trọn túi rồi mới vào chi tiết |
| Nói "thanh lý", "xả" | Kể công năng hoặc đố sức chứa (A4.7) |
| Thiếu cảnh kết đẹp | Quay thêm 5 giây túi đứng yên, đừng kết bằng cảnh rung |
| Cùng SKU, hai video na ná | Đổi hẳn khuôn: một bài chi tiết, một bài sức chứa hoặc phối đồ |
