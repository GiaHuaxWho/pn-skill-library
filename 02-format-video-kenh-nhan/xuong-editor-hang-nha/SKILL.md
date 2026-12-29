---
name: vpc-xuong-editor
description: >
  Quy trình làm video cho kênh Xưởng Đồ Da VPC - Hàng Nhà (xưng "em / xưởng em", gọi "anh chị"): cổng nguồn chỉ nhận sản phẩm Hàng Nhà VPC,
  viết lời bám hình, dựng, đo kỹ thuật, chấm độc lập. Chỉ dùng cho Kênh Xưởng; kênh Nhạn dùng nhan-core.
---

# Kênh Xưởng Đồ Da VPC - Hàng Nhà

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** làm video cho *Xưởng Đồ Da VPC - Hàng Nhà*, 30–60 giây.
- **LUẬT SỐ MỘT: CHỈ chạy 100% sản phẩm Hàng Nhà VPC.** Cấm hàng xưởng ngoài, cấm footage chế tác của xưởng khác, kể cả khi đã cắt logo. Không chắc có phải hàng nhà không thì coi là không phải.
- **Trạng thái kênh:** Đang hoạt động — chỉ sản xuất và đăng 100% sản phẩm Hàng Nhà VPC.
- **Ai dùng:** 1 người + 1 AI bất kỳ. Chấm lời, chấm video thì mở **New Chat**.

## 2. Đầu vào cần chuẩn bị
- **Mã SKU Hàng Nhà** và chất liệu theo bảng kho.
- Clip quay tại xưởng nhà hoặc trong kho sản phẩm của nhà. Clip sạch, không lặp ≥ 16–20 giây; **thành phẩm thật ≥ 6 giây**.
- Giọng đọc của kênh Xưởng (`voice_id` riêng trong `workspace.json`), tốc độ 1,05.
- Nhạc nền không lời theo cảm xúc bài.

## 3. Quy trình từng bước

### Bước 1. Cổng nguồn, trước khi viết lời
Xuất ảnh lưới có mốc giây:
```bash
ffmpeg -y -v error -i src/nguon.mp4 -vf "fps=2,scale=270:-1,tile=6x8" -frames:v 1 -update 1 work/canh.jpg   # ô n = giây (n−1)/2
```
Nhận khi đủ cả sáu:
- [ ] Sản phẩm có mã SKU Hàng Nhà, khớp ảnh trong kho.
- [ ] Clip sạch ≥ 16–20 giây, thành phẩm ≥ 6 giây.
- [ ] Không logo dập của xưởng khác, không tiền, thẻ ngân hàng, chữ ký, mặt người lạ.
- [ ] Có chi tiết lạ cho 0–2 giây đầu.
- [ ] Mọi hành động định nói đều thấy trên ảnh lưới.
- [ ] Không trùng đề tài và nguồn với video đã làm.

Thiếu một điều thì đổi nguồn, chưa viết lời. Phóng to mọi hoa văn dập, ngăn mở, mặt sau: ảnh lưới nhỏ hay bỏ sót logo.

### Bước 2. Lời
- Xưng **"em / xưởng em"**, gọi **"anh chị"**. Không "tôi", không "người thợ", không "quý khách", không "trong đoạn phim này".
- Lời bám 100% hình. Không lặp ý câu 1 và câu 2. **Không liệt kê công đoạn kiểu dạy nghề.** Không kết bằng câu đố vô nghĩa ("anh chị đoán xem đây là ví gì?").
- Khung: hook chi tiết lạ (0–3) → vì sao làm vậy (3–15) → chỗ khó hoặc lựa chọn của xưởng (15–35) → thành phẩm và câu hỏi (35–45).
- Viết hai nhịp: bung ý trước, gọt sau. Chấm trong New Chat ≥ 6,5/10. **Người duyệt duyệt chữ rồi mới tạo giọng.**
- Lời gửi TTS đủ chấm phẩy; phụ đề bỏ dấu câu. Lấy giờ từng từ bằng Whisper (`--model small --language vi --word_timestamps True`).

### Bước 3. Dựng
| Mục | Thông số |
|---|---|
| Khung | 1080×1920, 30 fps, tràn khung |
| Cảnh | ≥ 2,5 giây mỗi cảnh, tốc độ 0,8–1,5 lần, không lặp cảnh, không clip tạo dáng |
| Điểm cắt | Cách mốc cắt sẵn trong nguồn ≥ 0,3 giây |
| Phụ đề | `DT Phudu Bold` trắng viền đen, ~54 px, tâm y ≈ 78%, ≤ 2 dòng, ngắt theo cụm nghĩa |
| Thumbnail | Nền đen; 2–3 dòng IN HOA trắng + vàng kem `#E5C98B` ở y 0–400; ảnh thành phẩm 1080×1230 ở y 400–1630. Đặt ở 3 khung đầu |
| Kết | Thành phẩm thật, đứng vững; đuôi 1,5–2 giây sau lời |

### Bước 4. Âm thanh
Chỉ giọng + nhạc, nhạc thấp hơn giọng **18–22 LU**, tổng **−12,5 ± 0,5 LUFS**, đỉnh ≤ −1,5 dBTP, nhạc ra mờ ~1,2 giây. ASMR chỉ khi Người duyệt yêu cầu rõ. Lệnh trộn: `nhan-core`, mục 4.

### Bước 5. Chấm và gửi
Đo theo mục 5, mở **New Chat** cho AI chấm (ngưỡng 8,0/10), sửa tối đa một lượt, gửi Người duyệt kèm điểm và lỗi còn lại. Bị trả có lý do rõ thì sửa luôn; lý do mơ hồ thì hỏi.

## 4. Mẫu dùng ngay
**Lời mẫu, ví Hàng Nhà** (chỉ giữ câu có hình chứng minh)
> Chiếc ví này xưởng em để riêng một ngày chỉ làm cạnh. Anh chị nhìn mép, bốn lớp da mà sờ như một. Sơn một nước, chờ khô, mài, rồi mới sơn tiếp. Vội là nó gợn ngay. Khách không ai hỏi chỗ này đâu, chỉ thấy cầm lên êm tay. Ví anh chị đang dùng, mép còn liền hay đã tách lớp rồi?

**Bảng cảnh:** `giây | câu lời | SKU | file | giây vào–ra | chi tiết phải thấy`

**Prompt:** *"Đây là ảnh lưới nguồn (ô n = giây (n−1)/2), mã SKU và chất liệu theo kho. Lập bảng cảnh, mỗi cảnh ≥ 2,5 giây. Chỉ viết hành động thấy trong ảnh. Thấy logo, chữ lạ hoặc món không giống SKU thì báo ngay, đừng viết lời."*

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| **Hàng Nhà** | 100% cảnh là sản phẩm nhà, có SKU | Có dù chỉ một cảnh hàng xưởng ngoài |
| Xưng hô | "em / xưởng em – anh chị" | "Nhạn", "tôi", "bạn" |
| Hình khớp lời | Đúng công đoạn, đúng thứ tự | Nói búa mà hình là keo |
| Thành phẩm | ≥ 6 giây tổng, kết đứng vững | Thiếu |
| Mối nối | Không lóe khung, không hai điểm cắt cách < 0,3 giây | Có |
| Kỹ thuật | 1080×1920, 30 fps, −12,5 ± 0,5 LUFS, không đứng hình | Khác |

```bash
ffmpeg -hide_banner -nostats -i output/final.mp4 -vn -af ebur128=peak=true -f null -
ffmpeg -hide_banner -nostats -i output/final.mp4 -an -vf "blackdetect=d=0.1:pix_th=0.1,freezedetect=n=0.003:d=0.3" -f null -
ffmpeg -hide_banner -nostats -i output/final.mp4 -an -vf "select='gt(scene,0.2)',showinfo" -f null -    # đọc pts_time từng điểm cắt
```

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Sản phẩm có dập tên xưởng khác | Loại nguồn. Không xóa, không làm mờ; quay hàng nhà thay vào |
| Cảnh búa đóng nhanh bị nhận nhầm là điểm cắt | Xem khung quanh mốc đó, gộp thành một cảnh liền |
| Chữ nước ngoài lọt vài khung | Xuất ảnh lưới 5 khung/giây ở đoạn nghi ngờ |
| Vá bảng cảnh ba bốn lần vẫn thiếu hình | Đổi nguồn ngay từ đầu |
| Lời nói công đoạn mà clip không có | Bỏ câu đó, không tìm clip xưởng khác bù vào |
