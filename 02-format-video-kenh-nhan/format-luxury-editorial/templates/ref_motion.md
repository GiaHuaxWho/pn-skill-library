# Nhịp dựng và độ sáng của mẫu tham khảo

Số đo lấy từ một video tạp chí dài khoảng 100 giây, xem ở 5 hình mỗi giây, nên mốc có sai số 0,2 giây. Dùng để hiểu cách lớp thẻ vào ra, không dùng để chép lại nội dung.

| Giây trong mẫu | Điều xảy ra | Áp dụng khi dựng |
|---|---|---|
| 0,4–2,4 | Nhãn nhỏ, hai hàng tít, bản đồ và ô ảnh lần lượt hiện. Nền vẫn chuyển động | Đưa cả câu mở lên khung đầu, sau đó mới cho từng điểm sáng lên |
| 8,4–9,6 | Bản đồ tan vào nền chương mới. Nhãn vào ở 9,2, tên đọc rõ ở 9,6 | Hòa nền quanh lúc giọng đọc số chương, chữ đứng yên sau nhịp vào |
| 9,6–10,2 | Vùng thẻ sáng dần: 68 → 101 → 199 → 235 trên thang 255 | Thẻ vào trong khoảng 0,5 giây, kéo mắt người xem bằng chênh sáng |
| 13,8–14,2 | Vùng thẻ cũ tối lại: 250 → 132 → 109 | Thẻ mới đến thì thẻ cũ lùi xuống khoảng 76% độ đục |
| 91,6–93,6 | Các thẻ cũ gom lại theo cụm | Gom lại các cặp tên và năm theo lời đọc trước khi vào câu kết |

## Rút ra

- Nhịp nằm ở lớp thẻ, không nằm ở việc cắt cảnh liên tục. Cứ 1–2 giây có một thông tin mới.
- Vùng giấy phải sáng hơn nền rất rõ. Chụp màn hình rồi thu bằng cỡ điện thoại để kiểm.
- Chữ gốc trên trang web thường quá nhỏ. Thông tin cần nhớ phải tách ra thành nhãn lớn.
- Phụ đề giữ một hàng và đặt cao hơn mép dưới để tránh nút của nền tảng.
