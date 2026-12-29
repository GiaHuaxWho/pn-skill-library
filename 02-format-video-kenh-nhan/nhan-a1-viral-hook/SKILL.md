---
name: vpc-nhan-a1
description: >
  Tuyến A1 (Thu hút) của kênh Chị Nhạn: video ngắn 11–20 s dạng đố, so sánh, chọn số, cột tiến độ; không bắt buộc có Chị Nhạn trong hình.
  Đọc kèm nhan-core (khung chuẩn chung) và nhan-content (ý tưởng, lời, mã A1.x). Không dùng cho Xưởng/A2/A3/A4.
---

# Nhạn A1: thu hút

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** cần kéo người xem mới bằng video **11–20 giây** (đố vui 3 câu A1.8 dài 20–30 giây, xem `format-do-vui-do-da`).
- **Kênh:** Nhạn 1, Nhạn 2, và Nhạn 3 khi kế hoạch có.
- **Trọng tâm:** nhịp nhanh, đố, so sánh, cột tiến độ. **Không bắt buộc có Chị Nhạn trong hình.**
- **Ai dùng:** 1 người + 1 AI bất kỳ. Chấm lời và chấm video thì mở **New Chat**.

## 2. Đầu vào cần chuẩn bị
- Mã hướng A1.1–A1.8 trong `nhan-content`.
- 2–8 món đồ hoặc miếng da thật, quay cùng góc, cùng ánh sáng, máy đứng yên.
- Đáp án đã kiểm chứng. Da thật giả chỉ làm khi xưởng thử thật và quay được.
- Giọng đọc 40–80 chữ, nhạc nền nhịp nhanh vừa.

## 3. Quy trình từng bước
1. **Chọn một việc cho người xem làm:** đoán, so hoặc chọn. Một video một ý.
2. **Khung đầu (giây 0)** là món đồ hoặc câu hỏi. Không chào, không logo. Tắt tiếng vẫn hiểu.
3. **Hiện tiến độ nhìn thấy được:** cột số lấp dần, điểm, đếm 3-2-1, ô "?".
4. **Giữ nhịp theo mã:** A1.2 là 5 món × 3 giây; A1.3 là ~2,5 giây mỗi cặp; các mã khác 1,5–3 giây mỗi cảnh.
5. **Chỉ đúng chỗ cần nhìn:** khoanh tròn hoặc mũi tên; chia đôi để so sánh; chữ tình huống bên trái → món + đáp án bên phải.
6. **Đặt chữ theo vùng:**

| Vùng y | Nội dung |
|---|---|
| 250–600 | Chữ hook, số tập. Hai tầng: một dòng nghiêng, một dòng đậm IN HOA, một từ khóa màu nhấn. Tắt sau giây 3 |
| 600–1380 | Món đồ. Cột tiến độ sát trái, x ≥ 80 |
| 1420–1580 | Phụ đề |

   Chữ và motion nằm trong x 80–940, không đè mặt.
7. **Kết bằng đúng một câu hỏi**, chữ vàng `#FFDF00`, giữ dấu "?".
8. **Âm thanh:** giọng + nhạc, nhạc thấp hơn giọng 18–22 LU, tổng −12,5 LUFS, đỉnh ≤ −1,5 dBTP. Không tiếng "pop" khi chữ hiện.

## 4. Mẫu dùng ngay
**A1.1 "Miếng nào là da thật?", 16 giây**
| Giây | Hình | Chữ trên hình | Lời |
|---|---|---|---|
| 0–2,5 | Hai miếng da cạnh nhau, ngón tay ấn cùng lúc | MIẾNG NÀO LÀ DA THẬT? | "Miếng nào là da thật?" |
| 2,5–6 | Ấn, gập từng miếng | 1 · 2 | "Nhìn chỗ Nhạn ấn xuống nhé." |
| 6–9 | Giữ khung, đếm | 3 · 2 · 1 | (im, để đoán) |
| 9–13 | Cận miếng đúng, khoanh nếp nhăn | SỐ 2 | "Số hai. Da thật nhăn li ti quanh ngón tay." |
| 13–16 | Cặp thứ hai, chưa có đáp án | CÒN CẶP NÀY? | "Còn cặp này, bạn chọn số mấy?" |

Câu giải thích chỉ dùng khi hai miếng trong clip cho thấy đúng như vậy.

**Prompt:** *"Tuyến A1, mã <A1.x>. Tôi có các món: <…>. Lập bảng giây | hình | chữ | lời như mẫu, tổng dưới 20 giây, mỗi cảnh không quá 3 giây. Câu nào cần kiểm chứng thì đánh dấu."*

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Thời lượng | 11–20 giây | Dài hơn mà không thêm việc cho người xem |
| Giây 0 | Đã có món đồ hoặc câu hỏi, đang chuyển động | Ảnh tĩnh, màn đen, lời chào |
| Tắt tiếng | Vẫn biết phải đoán gì | Phải nghe mới hiểu |
| Đáp án | Kiểm chứng được, có nguồn nếu nói hãng, giá, nước | Đoán theo mạng |
| Tiến độ | Có số, điểm hoặc đếm ngược | Không biết còn bao lâu |
| Kỹ thuật | 1080×1920, 30 fps, −12,5 ± 0,5 LUFS | Khác |

Vắng Chị Nhạn không bị trừ điểm; không bắt buộc có cảnh thành phẩm cuối. Nói rõ hai điều này trong prompt khi mở **New Chat** để chấm. Lệnh đo nằm ở `nhan-core`, mục 5.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Hai món quay khác góc nên so sánh không công bằng | Quay lại cùng chân máy, cùng ánh sáng |
| Đếm ngược quá nhanh | Để trống 1,5–2 giây thật |
| Nhồi thêm mẹo ở cuối | Cắt, để dành tập sau |
| Chữ hook ở lại đè món đồ | Tắt sau giây 3 |
| Nguồn hãng, giá bị hỏi lại | Ghi vào `so_lieu_nguon.md`, không ghi nguồn lên hình |
