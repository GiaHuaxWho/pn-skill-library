---
name: phoi-do-theo-tui
description: Làm video dọc "phối đồ theo túi" (lookbook, mã A4.3) cho kênh Nhạn từ A đến Z, gồm kịch bản 4 set × 4 túi Hàng Nhà, ảnh người mẫu có túi thật, footage túi thật, giọng Chị Nhạn, dựng và QC. Dùng khi cần video phối đồ, lookbook, hoặc "chọn túi trước rồi phối đồ".
---

# Video phối đồ theo túi (A4.3)

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** muốn giới thiệu 4 mẫu túi nhà trong một video **35–40 giây**, mỗi túi một dịp và một bộ đồ.
- **Kênh:** Nhạn 1, Nhạn 3.
- **Ai dùng:** 1 người + 1 AI bất kỳ, thêm một công cụ tạo ảnh nhận được ảnh tham chiếu (tùy chọn). Không có công cụ tạo ảnh thì chụp người mẫu thật.

**Cách chạy bằng 1 AI:** phiên 1 viết lời, viết prompt ảnh, lập bảng cảnh, dựng theo `BRIEF_DUNG_MAU.md`. Chấm lời và chấm video thì mở **New Chat**.

## 2. Đầu vào cần chuẩn bị
- **4 túi Hàng Nhà** theo mã SKU, mỗi túi có ảnh nền sạch và clip thật. Xem footage trước rồi mới chốt túi. Tránh dáng Birkin hoặc Kelly.
- Vấn đề của một người cụ thể (tủ đồ chỉ có vài màu, sắp đi tiệc, đi làm cả tuần).
- 8 ảnh người mẫu: mỗi set 2 góc khác nhau, cùng một gương mặt.
- 1–2 clip Chị Nhạn làm thật và 1 clip nền thật cho câu bán nhẹ.
- Giọng ~110–140 chữ, nhạc nền nhịp nhanh, không lời.

## 3. Quy trình từng bước

### Bước 1. Kịch bản 8 câu
1. Người cụ thể + vấn đề.
2. Góc nhìn ngược: "Nhạn làm ngược: chọn túi trước, rồi mới phối đồ theo túi."
3. – 6. Bốn dịp × 4 túi. Mỗi câu: dịp → bộ đồ → tên túi → cách đeo + lý do ngắn ("dây rút thả lỏng cho mềm", "cầm tay cho bộ đồ bớt cứng").
7. Bán nhẹ, Chị Nhạn nói: "Bạn muốn đổi màu cho hợp tủ đồ đang có, Nhạn nhận làm thêm."
8. Câu hỏi: "Nếu là bạn, bạn xách set số mấy?" Dùng luôn làm tiêu đề.

Duyệt chữ xong mới tạo giọng.

### Bước 2. Ảnh người mẫu
- Người mẫu trẻ, khoảng 25 tuổi, **một gương mặt cho cả 4 set**: làm set 1 trước, các set sau dùng ảnh set 1 làm tham chiếu người và ảnh túi thật làm tham chiếu túi.
- Prompt dạng văn xuôi 70–110 từ tiếng Anh (mẫu ở mục 4). Bối cảnh Việt cụ thể, mỗi set một tư thế, ánh sáng dịu, da có lỗ chân lông mờ, túi trĩu xuống theo trọng lượng.
- **Không viết** "photorealistic, 8k, cinematic, ultra detailed, HDR", không xin thêm "grain".
- Màu trung tính, không ám vàng. Túi chiếm khoảng 1/5 khung, chừa chỗ đặt chữ.
- Soát từng ảnh: cùng mặt, đủ ngón, đủ chân khi ngồi, **túi đúng phom, đúng màu, đúng khóa so với ảnh thật**. Sai túi thì bỏ ảnh.
- Ảnh do AI tạo thì báo Người duyệt biết và bật nhãn nội dung AI của nền tảng khi đăng nếu nền tảng yêu cầu.

### Bước 3. Làm ảnh chuyển động
Mặc định dùng ảnh tĩnh, đẩy máy chậm **đều tốc độ** (tăng giảm tốc làm khung đầu, khung cuối như đứng):
```bash
ffmpeg -y -v error -loop 1 -framerate 30 -i src/set1_a.png -t 2 -vf "scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1+0.06*on/60':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30" -pix_fmt yuv420p work/set1_a.mp4
```
Có công cụ ảnh → video thì làm clip 4–5 giây, 9:16, máy đứng yên, chỉ cười mỉm, động tác nhỏ, túi không đổi dáng. Kiểm giá trước khi bấm tạo.

### Bước 4. Dựng theo mốc (video mẫu 37 giây)
| Mốc | Cảnh |
|---|---|
| 0–3,4 | Hook: cận người mẫu với túi, chữ nêu vấn đề |
| 3,4–6,7 | Chị Nhạn khâu, chữ "NHẠN LÀM NGƯỢC" |
| 6,7–9,1 | 4 ảnh túi thật kèm tên túi |
| 9,1–30,4 | 4 set. Mỗi set: ảnh góc 1 (nhãn "01 + dịp") → footage túi thật → ảnh góc 2 |
| 30,4–33,4 | Chị Nhạn, câu bán nhẹ |
| 33,4–37,0 | Lưới 2×2 đánh số + câu hỏi vàng |

- Cắt thẳng theo câu, **1,4–2,9 giây mỗi cảnh**. Không nháy, không quét, không chèn người mẫu khác vào giữa hai ảnh cùng set.
- Nhãn dịp ở y 1270–1400, đặt bên không có túi. Bỏ nhãn ở cảnh cận túi.
- Phụ đề dưới 30 ký tự mỗi dòng; dài hơn thì tách hai dòng theo `words.json`.
- Màu người mẫu: `eq=saturation=1.04`, không đẩy đỏ.
- Bìa: ảnh set đẹp nhất, chữ đặt ở vùng trống, không đè mặt hoặc túi. Bìa chiếm 3 khung đầu; muốn không lệch tiếng thì **thay** 3 khung đầu, không chèn thêm.

### Bước 5. Âm thanh
Chỉ giọng + nhạc, nhạc thấp hơn giọng 18–22 LU, tổng −12,5 LUFS, đỉnh ≤ −1,5 dBTP. Không tiếng "pop" khi chữ hiện. Lệnh trộn: `nhan-core`, mục 4.

## 4. Mẫu dùng ngay
**Lời mẫu**
> Chị khách ba mươi tư tuổi, tủ đồ chỉ có kem, nâu và đen, nhờ Nhạn chọn túi cho đủ một tuần. Nhạn làm ngược: chọn túi trước, rồi mới phối đồ theo túi. Đi làm: sơ mi kem, quần nâu, túi <tên 1>, đeo vai là vừa vặn. … Nếu là bạn, bạn xách set số mấy?

**Prompt ảnh (tiếng Anh)**
> A raw, casual iPhone snapshot taken at a second-floor café in Hanoi's Old Quarter. The same young Vietnamese woman from the reference photo, wearing a cream shirt and brown trousers, sits by the window stirring her coffee, looking away from the camera. The bag from the reference image rests heavily on her lap, slumping softly, pressing small creases, catching a soft shadow from her arm; keep its exact shape, colour and hardware. Soft overcast daylight, muted highlights, dry matte skin with faint pores. Her face and the bag are in focus; the background falls gently soft. Vertical 9:16, empty space in the upper third.

**Giao dựng:** sao chép `BRIEF_DUNG_MAU.md`, điền dự án của bạn rồi dán cho AI.

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Túi trong ảnh | Khớp ảnh thật về phom, màu, khóa | Sai khóa, thêm chi tiết |
| Người | Cùng một mặt, đủ tay chân | Lệch mặt, mất ngón |
| Màu | Trung tính | Ám vàng |
| Nhịp | 1,4–2,9 giây mỗi cảnh, không đứng hình | Khựng ở đầu hoặc cuối ảnh |
| Phụ đề | Đúng từng chữ với `loi_thoai_chot.txt`, không tràn mép | Sót chữ của bài mẫu |
| Nhãn, chữ | Không đè mặt, không đè túi | Đè |
| Hàng | 4 túi Hàng Nhà, đúng SKU | Túi trên mạng |
| Kỹ thuật | 1080×1920, 30 fps, −12,5 ± 0,5 LUFS | Khác |

```bash
ffmpeg -hide_banner -nostats -i output/final.mp4 -an -vf "freezedetect=n=0.003:d=0.3" -f null -
ffmpeg -y -v error -i output/final.mp4 -vf "fps=2,scale=216:-1,tile=8x10" -frames:v 1 -update 1 qc/luoi.jpg
```
**Luôn tự xem ảnh lưới**, kể cả khi AI báo "không lỗi". Sau đó mở **New Chat**, đưa ảnh lưới kèm 4 ảnh túi thật để AI đối chiếu.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Ảnh ra sọc hoặc bị cuộn khi dựng bằng Python | Đưa ảnh về đúng 1080×1920 trước khi ghi khung |
| Clip hết sớm, đứng khung cuối | Giây vào + độ dài phải nhỏ hơn độ dài clip |
| Clip 24 fps bị giật | Đổi về 30 fps, xem lại từng giây; vẫn giật thì dùng ảnh đẩy máy |
| Hình trễ tiếng 0,1 giây | Bìa bị chèn thêm 3 khung; thay khung thay vì chèn |
| Người mẫu cười rung người | Prompt: "a soft, closed-mouth smile, small calm movements only" |
| Clip ngang mất túi khi cắt dọc | Cắt 4:5 quanh túi đặt trên nền mờ, không kéo giãn |
