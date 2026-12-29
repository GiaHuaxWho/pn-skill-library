---
name: fb-bai-dang-anh-hang-ngay
description: Quy trình đăng 1 bài ảnh tổng hợp mẫu túi cần đẩy mỗi ngày trên Facebook (giọng editorial ngắn gọn, 10–15 ảnh chụp thật từng túi lẻ, không chèn chữ/giá lên ảnh) để kéo tương tác hỏi giá tự nhiên.
---

# Bài ảnh tổng hợp mẫu túi trên Facebook, 1 bài mỗi ngày

## 1. Mục tiêu & Khi nào dùng

Mỗi ngày một album để người xem tự bấm vào mẫu mình thích và hỏi giá.

**Áp dụng** cho Nhạn 1, Nhạn 2, Nhạn 3. Đăng lệch giờ với Reels, gợi ý 12:00 trưa hoặc 20:00 tối, sau đó chỉnh theo số liệu trang.

**Cách chạy bằng 1 AI:** gửi file này, danh sách mẫu cần đẩy và ảnh đã chọn. AI giúp xếp thứ tự và viết caption. Bạn đăng bằng Meta Business Suite. Bước soát thì mở **New Chat**.

## 2. Đầu vào cần chuẩn bị

- Danh sách mẫu cần đẩy từ bảng tồn kho: mã, màu, còn hàng hay không.
- **10–15 ảnh chụp thật, mỗi ảnh một túi**, cạnh ngắn từ 1080 px, cùng kiểu ánh sáng.
- 1 ảnh chân dung Chị Nhạn cầm túi trong showroom.
- Danh sách góc và mẫu đã đăng 7 ngày gần nhất để khỏi lặp.
- Thư mục `./du-an/bai-anh/<ngày>/`.

## 3. Quy trình từng bước

1. **Chọn góc trong ngày,** xoay vòng 6 góc:
   1. Dịp trong năm: cuối năm, Tết, 8/3, mùa cưới.
   2. Công năng: túi đi làm, túi nhỏ cuối tuần.
   3. Chất liệu: da bò hạt, da Togo mềm, da đan, da cá sấu.
   4. Bảng màu: nâu bò, cà phê, đen, kem, xám voi.
   5. Phom mềm và phom đứng.
   6. Quà tặng: mẹ, vợ, hoặc tự thưởng.
2. **Chọn ảnh.** Bỏ ảnh mờ, lệch sáng, dính thẻ giá, dính thông tin khách. Không lấy ảnh của người khác. Kiểm đúng mã túi trước khi viết chất liệu.
3. **Không sửa thành quảng cáo.** Không ghép nhiều túi vào một ảnh, không chèn chữ, mã, giá, khung.
4. **Xếp thứ tự** rồi đặt tên `01_<mã>.jpg`, `02_<mã>.jpg`…
   - Ảnh 1–2: hai mẫu phom đẹp và nét nhất, vì hiện to nhất.
   - Ở giữa: theo đúng thứ tự các nhóm trong caption.
   - Ảnh cuối: Chị Nhạn cầm túi.
5. **Viết caption 40–65 từ,** 2–3 đoạn ngắn, xưng "Nhạn", gọi "bạn / mọi người". Kết bằng một câu hỏi nhẹ. Không giá, không số điện thoại, không giục mua, không viết hoa giật tít.
6. **Rà giọng** theo `humanizer-tieng-viet`, chế độ Nhúng.
7. **Hashtag** một dòng cuối: `#dd10 #a4 #nhannhan #dodathucong #tuida` (không dùng `#VanPhongCac` / `#VPC`). Hai mã đầu là mã nội bộ của đợt và tuyến, đổi theo kế hoạch.
8. **Người duyệt chốt** cả bộ ảnh lẫn caption.
9. **Đăng.** Meta Business Suite → Tạo bài viết → chọn đúng trang → thêm ảnh theo số → dán caption → xem trước → hẹn giờ.
10. **Sau khi đăng.** Mở bài trên điện thoại xem lưới ảnh. Lưu link vào bảng theo dõi. Trả lời từng bình luận hỏi giá và mời xem inbox; không ghim báo giá chung.

**Tùy chọn tự động hóa (nếu máy có sẵn):** có script đăng qua Graph API thì chạy thử không đăng trước, xem đúng trang, đúng thứ tự ảnh rồi mới đăng thật. Token để ngoài repo.

## 4. Mẫu / Ví dụ

**Caption góc công năng (50 từ):**

> Có ngày bạn cần chiếc túi bỏ vừa sổ, sạc và chai nước. Có ngày chỉ cần điện thoại với thỏi son.
>
> Nhạn xếp mấy mẫu đi làm lên trước, mấy mẫu nhỏ cho cuối tuần ở phía sau.
>
> Bạn thường mang nhiều đồ hay thích ra đường cho nhẹ?

**Thứ tự ảnh:** `01` tote nâu, `02` tote đen, `03`–`07` túi đi làm, `08`–`12` túi nhỏ, `13` Chị Nhạn.

**Prompt dùng ngay:** *"Đây là 13 ảnh túi có mã và chất liệu đã kiểm. Chọn góc 'bảng màu', xếp thứ tự ảnh, viết caption 40–65 từ giọng Nhạn. Không giá, không số điện thoại. Không tự thêm chất liệu tôi chưa ghi."*

## 5. Checklist ĐẠT / LOẠI

Mở **New Chat**, dán ảnh theo thứ tự và caption, yêu cầu đối chiếu từng dòng dưới đây.

| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Số ảnh | 10–15, mỗi ảnh một túi | Ít hơn 10, hoặc ảnh ghép |
| Ảnh thật | Hàng thật của nhà, đúng mã | Ảnh AI, ảnh kênh khác, sai mẫu |
| Bề mặt ảnh | Sạch | Có chữ, giá, mã, khung, thông tin khách |
| Caption | 40–65 từ, một câu hỏi cuối | Có giá, số điện thoại, giục mua |
| Chất liệu | Đúng bảng sản phẩm | Đoán theo ảnh |
| Lặp | Góc và ảnh đầu khác hôm qua | Trùng |
| Duyệt | Đã chốt cả ảnh và chữ | Chưa chốt |

## 6. Lỗi thường gặp & Cách sửa nhanh

| Lỗi | Sửa |
|---|---|
| Ảnh lên sai thứ tự | Đặt tên `01`, `02`…; kéo lại trong bản xem trước |
| Lưới đầu bị cắt mất túi | Chọn ảnh có khoảng trống quanh túi cho hai ô đầu |
| Bộ ảnh lệch màu | Bỏ ảnh lệch, đừng kéo màu tới mức sai màu da |
| Caption nghe như quảng cáo | Bỏ "tinh tế", "đẳng cấp"; thay bằng thứ bỏ vừa túi hoặc dịp dùng |
| Mẫu hết hàng vẫn đăng | Kiểm tồn trong ngày trước khi hẹn giờ |
| Đăng nhầm trang | Dừng, báo Người duyệt rồi mới xử lý bài đã lên |
