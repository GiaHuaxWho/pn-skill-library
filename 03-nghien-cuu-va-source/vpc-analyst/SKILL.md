---
name: vpc-analyst
description: >
  Đọc số liệu video đã đăng của các kênh Vân Phong Các (Facebook, Instagram, YouTube, TikTok): so với trung bình tuyến, giải thích video hay/dở,
  kết luận thử nghiệm A/B và xuất công thức nhân bản cho người lập kế hoạch, người dựng, người đăng.
  Chỉ đọc và viết báo cáo, không sửa, xóa hay đăng lại video.
---

# Đọc số liệu kênh và rút công thức

## 1. Mục tiêu & Khi nào dùng

Biến bảng số thành quyết định: làm thêm gì, bỏ gì, sửa gì ở kỳ tới.

**Dùng khi** hết tuần hoặc hết tháng, khi một bài lên hay xuống bất thường, hoặc khi cần kết luận một thử nghiệm.

**Cách chạy bằng 1 AI:** xuất CSV từ trang quản trị rồi dán cùng file này. Không xuất được thì chép bằng tay 10–20 bài gần nhất vào mẫu ở mục 4. Kiểm kết luận bằng **New Chat**.

**Ranh giới:** không xóa, ẩn, đăng lại bài ít view. Không dán token, cookie hay thông tin khách vào chat.

## 2. Đầu vào cần chuẩn bị

| Nguồn | Lấy ở đâu |
|---|---|
| Facebook, Instagram | Meta Business Suite → Thông tin chi tiết → Nội dung → Xuất dữ liệu |
| YouTube | YouTube Studio → Số liệu phân tích → Chế độ nâng cao → Xuất |
| TikTok | TikTok Studio → Số liệu phân tích → Nội dung |
| Thông tin sản xuất | Bảng kế hoạch: tuyến, SKU, câu hook, độ dài, nhạc, cách dựng |
| Đơn và inbox | Bảng bán hàng, chỉ lấy số đếm theo SKU, bỏ tên và số điện thoại |

Vị trí nút có thể đổi theo bản cập nhật của nền tảng. Ghi ngày giờ lấy số ở đầu bảng.

## 3. Quy trình từng bước

1. **Chuẩn hóa bảng.** Mỗi dòng là một bài trên một nền tảng. Cột nào thiếu thì ghi "Chưa có số liệu".
2. **Khóa mốc so sánh.** So ở mốc **72 giờ sau đăng**. Bài chưa đủ 72 giờ để riêng.
3. **Tính mức nền.** Lấy trung bình và trung vị theo từng kênh, từng tuyến, từng nền tảng, trong cùng tháng.
4. **Chấm đúng thước đo của tuyến:**

   | Tuyến | Chấm bằng |
   |---|---|
   | A1, A2, A3 | View, giữ chân, lưu, chia sẻ. Không chấm bằng số đơn |
   | A4 | Các số trên, thêm inbox và đơn |

   Bài **thắng** khi đạt từ **1,5 lần trung bình của chính tuyến đó**. Một bài đột biến kéo lệch trung bình thì ghi thêm số lần so với trung vị.
5. **Lấy nhóm 20% cao nhất và 20% thấp nhất.** Dưới 10 bài thì chỉ lấy 2 cao, 2 thấp và ghi "mẫu nhỏ".
6. **Xem lại các bài đó** theo `pt-video-phan-tich-doi-thu`, rồi trả lời:
   - Tuyến nào giữ chân tốt nhất trên từng nền tảng?
   - Hook 3 giây của nhóm cao khác gì nhóm thấp?
   - Độ dài, nhịp cắt, đồ họa và câu đầu caption liên quan thế nào tới tỷ lệ xem tiếp?
   - Điểm QC trước khi đăng có khớp kết quả thật không?
7. **Thử nghiệm A/B.** Chỉ so các bài cùng kênh, cùng giai đoạn, khác nhau một yếu tố. Ghi các yếu tố gây nhiễu như giờ đăng, có trả lời bình luận trong giờ đầu, có chia sẻ thêm.
8. **Viết bốn phần hành động:** công thức nhân bản, bài cần tái chế, việc cần cắt bỏ, tỷ lệ tuyến kỳ tới.

Bài được tái chế khi đạt trên 10.000 view hoặc từ 1,5 lần trung bình tuyến, và đã đăng từ khoảng 1 tháng. Giữ thân, đổi bìa, hook 3 giây và nhạc.

Cùng một lỗi lặp lại từ hai bài trở lên thì đề nghị sửa cuốn sách tương ứng, kèm mã bài làm bằng chứng.

## 4. Mẫu / Ví dụ

**Bảng dữ liệu:**

```csv
ma_bai,kenh,tuyen,nen_tang,ngay_gio_dang,do_dai_giay,cau_hook,view_72h,giu_chan_3s,luu,chia_se,binh_luan,inbox,don,ngay_lay_so
```

**Công thức nhân bản:**

| Phần | Ghi gì |
|---|---|
| Bằng chứng | Mã 2–3 bài, số lần so với trung bình tuyến |
| Hook | Hình đầu tiên và câu mở |
| Mạch | Các đoạn theo giây |
| Áp dụng tiếp | 2–3 chủ đề khác cùng khuôn |
| Điều chưa chắc | Yếu tố gây nhiễu |

**Báo cáo** lưu tại `./du-an/phan-tich/ANALYSIS_<ngày>.md`: dữ liệu và giới hạn → kết quả chính → vì sao cao, vì sao thấp → 3–5 công thức → tái chế → cắt bỏ → tỷ lệ tuyến.

**Prompt dùng ngay:** *"Đây là CSV 30 ngày. Tính trung bình và trung vị view 72 giờ theo kênh, tuyến, nền tảng. Chỉ ra bài từ 1,5 lần trung bình tuyến và 20% thấp nhất. Cột trống ghi 'chưa có số liệu'. Phần nào là suy luận thì nói rõ."*

## 5. Checklist ĐẠT / LOẠI

Mở **New Chat**, dán bảng số và phần kết luận, yêu cầu tính lại 3 con số bất kỳ và tìm kết luận không đủ mẫu.

- [ ] Có ngày lấy số và nguồn từng bảng.
- [ ] So cùng tuyến, cùng nền tảng, cùng mốc 72 giờ.
- [ ] A1–A3 không bị chấm bằng đơn hàng.
- [ ] Mỗi công thức có ít nhất hai bài làm bằng chứng, hoặc ghi "mới một bài, cần thử thêm".
- [ ] Bốn phần hành động đủ cụ thể để lên lịch ngay.

**LOẠI** khi điền số đoán, so bài mới đăng 1 ngày với bài 1 tháng, kết luận nguyên nhân từ một cặp bài, hoặc để lộ thông tin khách.

## 6. Lỗi thường gặp & Cách sửa nhanh

| Lỗi | Sửa |
|---|---|
| Cộng view bốn nền tảng rồi so | Tách từng nền tảng, vì cách tính view khác nhau |
| Một bài đột biến làm hỏng trung bình | Báo cả trung vị |
| Đổ lỗi cho cách đăng khi view tụt | Kiểm giờ đăng, hook, mặt bằng tháng trước khi kết luận |
| CSV mở ra lỗi chữ Việt | Nhập bằng mã UTF-8 trong Google Sheets hoặc Excel |
| Báo cáo dài mà không ai làm gì | Đưa bốn phần hành động lên đầu |
