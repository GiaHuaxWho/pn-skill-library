# Brief dựng mẫu: video phối đồ theo túi (A4.3)

Dùng cho mọi AI viết được lệnh `ffmpeg` hoặc Python. Sao chép vào `./du-an/<slug>/BRIEF.md`, thay phần trong `<…>` rồi dán cho AI.

## Việc cần làm
Dựng `output/final.mp4` dài `<37>` giây, 1080×1920, 30 fps, từ các file dưới đây. Chỉ ghi trong thư mục `./du-an/<slug>/`. Không đổi lời, không đổi giọng.

## Đầu vào
| File | Là gì |
|---|---|
| `voice/voice.mp3`, `voice/words.json`, `voice/loi_thoai_chot.txt` | Giọng, giờ từng từ, lời đã duyệt |
| `src/set1_a.png` … `src/set4_b.png` | Ảnh người mẫu, mỗi set 2 góc |
| `src/tui1.mp4` … `src/tui4.mp4` | Footage túi thật: `<mã SKU, tên túi>` |
| `src/nhan_khau.mp4`, `src/nhan_noi.mp4` | Chị Nhạn làm thật; Chị Nhạn cho câu bán nhẹ |
| `assets/nhac.mp3` | Nhạc nền không lời |

## Bảng cảnh
| Giây | Nguồn | Giây vào | Chữ trên hình | Vị trí chữ |
|---|---|---|---|---|
| `<0–1,7>` | `src/set1_a.png` | – | `<VẤN ĐỀ CỦA KHÁCH>` | y 250–600 |
| `<3,4–6,7>` | `src/nhan_khau.mp4` | `<2,0>` | NHẠN LÀM NGƯỢC | y 250–600 |
| `<9,1–11,5>` | `src/set1_a.png` | – | 01 · `<ĐI LÀM>` | y 1270–1400, bên không có túi |
| … | … | … | … | … |

## Yêu cầu
1. Trước khi dựng: kiểm `giây vào + độ dài cảnh` nhỏ hơn độ dài mỗi clip. Thiếu thì báo, không để đứng khung cuối.
2. Ảnh tĩnh: đẩy máy 1,00 → 1,06, tốc độ đều. Đưa ảnh về đúng tỉ lệ trước, không kéo giãn.
3. Bỏ hết tiếng clip gốc. Màu người mẫu `eq=saturation=1.04`, không đẩy đỏ, không lọc ấm.
4. Phụ đề theo `words.json`, chữ trắng viền đen, dưới 30 ký tự mỗi dòng, tâm y ≈ 1500. Đối chiếu từng chữ với `loi_thoai_chot.txt`.
5. Câu hỏi cuối chữ vàng `#FFDF00`, giữ dấu "?".
6. Nhạc thấp hơn giọng 18–22 LU, tổng −12,5 ± 0,5 LUFS, đỉnh ≤ −1,5 dBTP.
7. Bìa thay vào 3 khung đầu, tổng số khung không đổi. Chữ bìa không đè mặt, không đè túi.

## Nộp lại
- `output/final.mp4`, `output/thumbnail.png`, `qc/luoi.jpg` (2 khung/giây).
- Bảng số đo: kích thước, fps, số khung, LUFS, đỉnh, số đoạn đứng hình.
- Danh sách lỗi còn lại kèm mốc giây. Chỗ nào chưa kiểm thì ghi "chưa kiểm".
