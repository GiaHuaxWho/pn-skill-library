---
name: vpc-planner
description: >
  Lập kế hoạch sản xuất và đăng video theo tuần hoặc tháng cho các kênh Vân Phong Các: từ số liệu kênh, xu hướng và bảng tồn kho
  chia tỷ lệ tuyến A1–A4, xếp chủ đề theo mùa, lịch dựng, lịch đăng và danh sách bài thắng cần tái chế.
  Chỉ lập kế hoạch, không dựng video, không tạo voice, không đăng bài.
---

# Lập kế hoạch nội dung tuần / tháng

## 1. Mục tiêu & Khi nào dùng

Ra một bảng kế hoạch mà người dựng và người đăng mở lên là làm được: ngày nào, kênh nào, chủ đề gì, dùng hình gì, đăng lúc nào.

**Dùng khi** bắt đầu tuần hoặc tháng mới, có đợt đẩy tồn kho, hoặc sắp tới một dịp lễ.

**Cách chạy bằng 1 AI:** dán file này cùng số liệu kênh và bảng tồn kho. Không có P&N Hub hay công cụ nội bộ vẫn làm được bằng Google Sheets hoặc CSV. Bước soát kế hoạch thì mở **New Chat**.

| Kênh | Nội dung được lên lịch |
|---|---|
| Nhạn 1 - Xưởng Da Thủ Công | Đủ A1–A4 |
| Nhạn 2 - Soi Đồ Da | A1 đố vui, react và A2 kiến thức. Không lên chuyện đời thường |
| Nhạn 3 - Ghiền Đồ Da | Theo đợt Người duyệt chốt |
| Xưởng Đồ Da VPC - Hàng Nhà | Chỉ sản phẩm Hàng Nhà. Hỏi Người duyệt kênh có đang chạy không rồi mới xếp lịch |

A1 thu hút, A2 kiến thức, A3 đời thực (không bán), A4 giới thiệu sản phẩm và bán nhẹ.

## 2. Đầu vào cần chuẩn bị

| Bảng | Cột tối thiểu |
|---|---|
| Số liệu kỳ trước | Tên bài, kênh, tuyến, ngày giờ đăng, view sau 72 giờ, lưu, chia sẻ, inbox, đơn |
| Tồn kho | Mã SKU, tên túi, màu, số lượng, mức ưu tiên đẩy, link ảnh hoặc clip thật |
| Đã làm | Tên bài, mã SKU, link nguồn, kênh, ngày đăng |
| Ý tưởng | Kết quả từ `vpc-researcher`, chuyện thật của xưởng, câu hỏi của khách |
| Sức làm | Số video mỗi tuần làm nổi, số buổi quay được |

Thiếu số liệu kỳ trước thì ghi "Chưa có số liệu" và đưa kế hoạch khởi đầu. Không điền số đoán.

## 3. Quy trình từng bước

1. **Chốt mục tiêu.** Kênh nào, bao nhiêu video, từ ngày nào, dịp gì. Chưa có sản lượng thì đưa hai phương án: vừa sức và tăng tốc.
2. **Đọc số liệu.** Tuyến nào kéo view, lưu, chia sẻ; A4 nào ra inbox hoặc đơn; giờ nào tốt.
3. **Chia tỷ lệ tuyến.** Chưa có số liệu thì khởi đầu cho Nhạn 1: **A1 30%, A2 20%, A3 25%, A4 25%**. Có số thì mỗi kỳ chỉ dịch 5–10 điểm phần trăm để còn biết cái gì gây thay đổi.
4. **Chọn SKU cần đẩy.** Ưu tiên tồn nhiều và **đã có hình thật**. SKU chưa có hình thì xếp vào buổi quay trước.
5. **Viết danh sách chủ đề** rồi kiểm trùng ba lớp:
   - Bảng đã làm: tên bài, mã SKU, cả dạng không dấu.
   - Bài đã đăng trên kênh và bài đang chờ duyệt.
   - Ý hoặc nguồn từng bị loại.
6. **Thêm bài tái chế.** Chỉ lấy bài đạt trên 10.000 view hoặc từ 1,5 lần trung bình tuyến, đã đăng từ 1 tháng trở lên. Đổi bìa, hook 3 giây và nhạc, giữ thân. Ghi nhãn `[TÁI CHẾ]`. Tối đa 1–2 bài mỗi tuần.
7. **Tách hai lịch.** Lịch dựng đi trước ngày đăng 3–5 ngày. Lịch đăng ghi kênh, nền tảng, giờ.
8. **Kiểm nhịp.** Không để ba bài liền nhau cùng công thức hoặc cùng SKU. Mỗi ngày chừa một chỗ cho bài ảnh Facebook theo `fb-bai-dang-anh-hang-ngay`.
9. **Gửi Người duyệt** trước khi giao dựng.

### Luật KPI

- Một video chỉ đăng và tính KPI **một lần ở một kênh**. Muốn đẩy cùng SKU ở kênh khác thì làm video khác.
- KPI là mức tối thiểu. Bài kiến thức và bài ngoài KPI vẫn làm, nhưng không điền vào bảng KPI.

## 4. Mẫu / Ví dụ

Lưu tại `./du-an/ke-hoach/PLAN_<năm-tháng>.md` hoặc một tab Google Sheets.

| Mã | Kênh | Tuyến | SKU | Chủ đề và hook | Hình: có / cần quay | Giao dựng | Đăng | Tính KPI |
|---|---|---|---|---|---|---|---|---|
| N1-01 | Nhạn 1 | A4 | <mã> | "Túi này bỏ vừa laptop không?" | có 6 clip | T2 | T5, 19:40 | có |
| N2-01 | Nhạn 2 | A2 | | "Da thật mà vẫn bong, vì sao?" | cần quay thử nước | T3 | T7, 11:45 | không |
| N1-02 | Nhạn 1 | A3 | | `[TÁI CHẾ]` Chiếc ví cũ của khách | có, đổi hook | T4 | CN, 20:10 | không |

Giờ trong bảng chỉ là ví dụ. Giờ thật lấy từ số liệu kênh.

**Bản tóm tắt gửi Người duyệt** gồm bốn phần: tỷ lệ tuyến và căn cứ; dịp trong kỳ và bài tái chế; lịch tuần đầu; việc cần quyết.

**Prompt dùng ngay:** *"Đây là số liệu tháng trước, bảng tồn kho và danh sách đã làm. Lập kế hoạch 2 tuần cho Nhạn 1 và Nhạn 2, mỗi kênh 4 video một tuần. Ưu tiên SKU tồn nhiều đã có hình thật. Chỗ thiếu số thì ghi 'chưa có số liệu', không tự điền."*

## 5. Checklist ĐẠT / LOẠI

Mở **New Chat**, dán kế hoạch cùng bảng tồn và bảng đã làm, yêu cầu tìm dòng trùng, dòng thiếu hình và ngày không kịp.

- [ ] Tỷ lệ tuyến có căn cứ, hoặc ghi rõ là phương án khởi đầu.
- [ ] Dòng nào cũng có kênh, tuyến, hook, tình trạng hình, ngày dựng, ngày đăng.
- [ ] Đã kiểm trùng ba lớp. Bài tái chế có nhãn và đủ điều kiện.
- [ ] Không có video nào xuất hiện ở hai kênh.
- [ ] A3 không có giá hoặc lời mời mua. Nhạn 2 chỉ có A1 và A2.
- [ ] Ngày dựng cách ngày đăng ít nhất 3 ngày.

**LOẠI** khi bịa số liệu, xếp SKU không có hình mà không ghi "cần quay", hoặc giao làm trước khi Người duyệt chốt.

## 6. Lỗi thường gặp & Cách sửa nhanh

| Lỗi | Sửa |
|---|---|
| Kế hoạch đẹp nhưng không ai kịp làm | Đếm lại số giờ dựng, bỏ bớt A1 trước |
| Tuần nào cũng cùng một kiểu hook | Xếp lại theo 7 công thức trong `nhan-content` |
| Đẩy mãi một SKU | Mỗi SKU tối đa 2 video một tuần, khác góc kể |
| Đổi tỷ lệ quá mạnh sau một bài thắng | Chờ đủ số liệu cả tuyến, dịch từng 5–10 điểm |
| Lịch dựng và lịch đăng lệch nhau | Dùng cùng mã bài ở cả hai bảng |
