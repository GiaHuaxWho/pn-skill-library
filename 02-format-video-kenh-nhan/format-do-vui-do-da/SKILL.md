---
name: do-vui-do-da
description: Khuôn dựng video Đố vui / Trắc nghiệm đồ da 3 câu (nhánh A1.8), 20–30 giây, có đếm ngược và bảng điểm. Dùng khi muốn người xem tự đoán và bình luận số câu đúng.
---

# Đố vui đồ da 3 câu (A1.8)

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** cần video **20–30 giây** kéo bình luận "đúng mấy câu". Ví dụ đã làm: "Túi Baguette của Pháp hay Ý?", "Che tên rồi, túi này hãng nào?".
- **Kênh:** Nhạn 2 - Soi Đồ Da là chính, Nhạn 1 dùng được.
- **Ai dùng:** 1 người + 1 AI bất kỳ. Chấm câu đố và chấm video thì mở **New Chat**.

## 2. Đầu vào cần chuẩn bị
- 3 câu đố, mỗi câu 2–3 lựa chọn, đáp án có **nguồn mở được**. Câu dễ trước, câu bất ngờ cuối.
- Mỗi câu 1–2 hình rõ nét, 1080×1920 hoặc ngang 4K. Không logo hãng, không dáng Birkin hoặc Kelly.
- Clip Chị Nhạn cho câu mở và câu cuối (bắt buộc với Nhạn 2), nền thật, căn giữa khung.
- Giọng đọc 60–90 chữ, nhạc nền vui vừa phải.

## 3. Quy trình từng bước
1. **Kiểm đáp án trước khi viết.** Mở nguồn, ghi link vào `so_lieu_nguon.md`. Câu có hai đáp án đúng thì bỏ.
2. **0–3 giây, hook:** đưa thẳng câu đố đầu tiên kèm hình. Không vòng vo, không chào.
3. **3 câu, mỗi câu 5–7 giây:**

| Đoạn trong một câu | Giây | Trên hình |
|---|---|---|
| Ra đề | 1,5–2 | Nhãn `CÂU 1/3`, câu hỏi, 2–3 ô lựa chọn |
| Đếm ngược | **1,5–2, lặng thật** | `3 → 2 → 1`, giọng dừng để người xem đoán |
| Đáp án | 2–3 | Ô đúng sáng lên, `ĐÚNG +1`, một chi tiết bất ngờ dài một câu |

4. **Kết 3–4 giây:** bảng điểm ngang gọn + câu hỏi vàng `#FFDF00` "Bạn đúng mấy trên ba câu?".
5. **Chữ:** `DT Phudu` (thay thế: `Be Vietnam Pro ExtraBold`), ≤ 30 ký tự mỗi dòng. Ô lựa chọn trong x 80–940, y 600–1380. Phụ đề y 1420–1580.
6. **Hình** tràn khung, không viền. Người đứng một mình giữ nền thật; chỉ tách nền khi ghép góc cùng b-roll.
7. **Âm thanh:** chỉ giọng + nhạc, nhạc thấp hơn giọng 18–22 LU, tổng −12,5 LUFS, đỉnh ≤ −1,5 dBTP. Không tiếng "pop" khi chữ hiện.

## 4. Mẫu dùng ngay
| Giây | Hình | Chữ | Lời |
|---|---|---|---|
| 0–3 | Túi nhỏ đeo vai, cận | CÂU 1/3 · PHÁP hay Ý? | "Túi Baguette của Pháp hay Ý?" |
| 3–5 | Giữ hình, đẩy máy chậm | 3 · 2 · 1 | (lặng) |
| 5–8 | Ô Ý sáng lên | ĐÚNG +1 | "Ý. Tên lấy theo ổ bánh mì Pháp, nên nhiều bạn nhầm." |
| 8–15 | Câu 2, cận hai miếng da | CÂU 2/3 | … |
| 15–22 | Câu 3, khó nhất | CÂU 3/3 | … |
| 22–26 | Chị Nhạn + bảng điểm | BẠN ĐÚNG MẤY TRÊN BA CÂU? | "Bạn đúng mấy trên ba câu?" |

**Prompt:** *"Viết 6 câu đố đồ da, mỗi câu 2 lựa chọn, kèm đáp án, một chi tiết bất ngờ và link nguồn. Câu nào không có nguồn thì ghi 'chưa kiểm'. Tôi chọn 3 câu rồi bạn lập bảng giây như mẫu."*

**Dựng nhanh:** làm một câu hoàn chỉnh trong CapCut, nhân đôi thành ba, chỉ thay hình, chữ và giọng.

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Đáp án | Có nguồn, chỉ một đáp án đúng | Gây cãi vì đề mơ hồ |
| Khoảng đoán | 1,5–2 giây lặng thật | Đọc luôn đáp án |
| Nhịp | Mỗi câu 5–7 giây | Trên 8 giây |
| Lộ đáp án sớm | Không thấy trong hình, tên file, phụ đề | Phụ đề hiện trước |
| Kết | Câu hỏi vàng có dấu "?" | Kêu gọi follow |
| Kỹ thuật | 1080×1920, 30 fps, −12,5 ± 0,5 LUFS, không đứng hình | Khác |

Đo: `ffmpeg -hide_banner -nostats -i final.mp4 -vn -af ebur128=peak=true -f null -`. Ảnh lưới: `ffmpeg -y -v error -i final.mp4 -vf "fps=2,scale=216:-1,tile=8x8" -frames:v 1 -update 1 luoi.jpg`. Xong mở **New Chat**, nhờ AI trả lời ba câu đố khi chưa biết đáp án: nó hiểu sai đề thì sửa đề.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Hình đứng yên lúc đếm bị coi là đứng hình | Đẩy máy chậm 3–5% trong lúc đếm |
| Chị Nhạn lệch khỏi giữa khung | Căn lại theo mũi, không theo vai |
| Ba câu cùng một kiểu | Trộn: xuất xứ, chất liệu, công dụng |
| Chữ đẩy lệch để né giao diện app | Đặt đúng vùng an toàn, giảm số chữ |
