---
name: vpc-motion
description: >
  Thêm chữ động và đồ họa minh họa tinh tế (khoanh chi tiết, so sánh 2 cột, bộ đếm, thẻ 3 lỗi, thẻ tên, ảnh mẫu da, các bước,
  thẻ thông số) và cảnh chia đôi dải mờ vào video dọc kênh Nhạn. Dùng khi được yêu cầu "thêm motion", "chèn đồ họa", "so sánh 2 cột",
  "chia đôi màn hình" vào video đã dựng. Làm được bằng CapCut, Premiere hoặc ffmpeg.
---

# Chữ động & đồ họa minh họa sạch

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** giọng đang nói con số, so sánh, thứ tự hoặc chi tiết nhỏ mà hình thật không tự cho thấy.
- **Không dùng** để trang trí, để lấp chỗ thiếu footage.
- **Ai dùng:** 1 người + 1 AI bất kỳ. Dựng bằng CapCut / Premiere, hoặc nhờ AI viết lệnh `ffmpeg`. Chấm thì mở **New Chat**.

**Ba câu hỏi, một câu "không" là bỏ:**
1. Giọng có đang nói ĐÚNG ý này đúng lúc này không?
2. Motion có giúp hiểu điều footage không tự cho thấy không?
3. Có nền sạch, đủ dài, không mặt người để đặt không?

## 2. Đầu vào cần chuẩn bị
- Video hoặc bảng cảnh đã khớp giọng, `words.json`.
- Chữ và số **lấy từ lời đã duyệt**, không thêm mới.
- Clip nền dài hơn thời gian motion. **Xem hết cả đoạn**, không chỉ một khung.
- Font có đủ dấu: `DT Phudu` hoặc `Be Vietnam Pro` (thư mục `format-luxury-editorial/fonts/` có sẵn).

## 3. Quy trình từng bước

### Bước 1. Giữ hạn mức
**≤ 3 motion mỗi video, ≤ 1 cái mỗi 8–10 giây, ≤ 1 cảnh chia đôi trang trí (3–5 giây).** Hai cái đúng chỗ hơn ba cái cho đủ.

### Bước 2. Chọn mẫu
| Mẫu | Dùng khi giọng nói | Giới hạn |
|---|---|---|
| Khoanh chi tiết | "nhìn chỗ này" | Cảnh đứng yên ≥ 2 giây, vòng trúng chi tiết từ đầu tới cuối |
| So sánh 2 cột | A khác B | Mỗi ô ≤ 4 từ, ≤ 3 hàng |
| Bộ đếm, chi phí mỗi lần dùng | Một con số | Ghi phép tính bên dưới số |
| Thẻ 3 lỗi / danh sách | Ba điều | ≤ 3 mục, hiện dần theo giọng |
| Thẻ tên | Tên người, chất liệu | y ≈ 290, chỉ khi đầu người thấp hơn y 420 |
| Ảnh mẫu da | Các loại da | Ảnh thật của tấm da trong video, 1–3 ô lớn, rõ vân |
| Các bước | Quy trình | ≤ 4 bước, mỗi bước ≤ 4 từ |
| Thẻ thông số | Kích thước, chất liệu | Chỉ số có trong lời duyệt, đặt nửa dưới y 760–820 |
| Câu hỏi cuối | CTA | Vàng `#FFDF00`, viền đen dày, giữ dấu "?" |

### Bước 3. Đặt đúng vùng
- Chữ, thẻ trong **x 80–940, y 250–1380**. Phụ đề giữ **y 1420–1580**, không đè.
- Tiêu đề ≤ 6 từ. Thời gian giữ ≥ 0,5 giây + 0,3 giây mỗi từ.
- **Thẻ lớn không bao giờ đè mặt người.** Có mặt thì đẩy thẻ xuống dưới cằm ≥ 40 px, đáy ≤ y 1380, và không phủ tối cả khung. Không đủ chỗ thì đổi sang cảnh b-roll.
- Người đi lại nhiều thì coi như có mặt ở mọi chỗ họ đi qua.
- Ảnh mẫu da không đặt trên nền cùng tông: làm tối nền 45–65% hoặc đổi nền.
- Nền b-roll không mặt, xếp 3 ô (x, y, rộng×cao): `(80, 320, 540×420)`, `(400, 650, 540×400)`, `(80, 960, 600×380)`.

### Bước 4. Kiểm tĩnh 3 mốc trước khi xuất
Xuất 3 khung đầu, giữa, cuối của motion, mở từng ảnh:
```bash
ffmpeg -y -v error -ss 12.3 -i work/co_motion.mp4 -frames:v 1 -update 1 qc/motion_dau.jpg
```
Không chạm mặt, không lấn vùng phụ đề, vòng khoanh trúng chi tiết, dấu tiếng Việt đủ. Đạt cả 3 mới xuất.

### Bước 5. Chuyển động
Vào 0,3–0,5 giây, trượt nhẹ 20–50 px và mờ dần; ra 0,3 giây. Không nảy kiểu trò chơi, không hiệu ứng phát sáng, không emoji, không tiếng "pop". Sang cảnh thật bằng mờ nhẹ 0,2 giây.

### Bước 6. Cảnh chia đôi dải mờ, chỉ trong 2 trường hợp
| | TH1: ghép chế tác | TH2: tư liệu + người nói |
|---|---|---|
| Nửa trên | Chị Nhạn cúi nhìn xuống | Tư liệu, b-roll |
| Nửa dưới | Cận tay làm đồ da | Chị Nhạn |
| Đường chia | Dưới cằm ≥ 60 px + nửa dải mờ (thường y 950–1200) | **y 780–850** |
| Kiểm | Khớp hướng sáng, màu da tay, tỉ lệ người; lệch rõ thì bỏ | Đỉnh tóc cách dải mờ ≥ 60 px, cằm ≤ y 1400 |

Dải mờ 120–180 px. Không đặt thêm thẻ lớn lên nửa có người. TH1 không dùng cảnh Chị Nhạn nhìn máy.

## 4. Mẫu dùng ngay
**Chia đôi TH2** (đường chia y 820, dải mờ 150 px, đẩy người xuống 330 px)
```bash
# tạo mặt nạ một lần; 745 = 820 − 75
ffmpeg -y -v error -f lavfi -i "color=black:s=1080x1920,format=gray,geq=lum='255*clip((Y-745)/150,0,1)'" -frames:v 1 -update 1 work/mat_na.png
# tren.mp4 và duoi.mp4 đều là 1080×1920, 30 fps
ffmpeg -y -v error -i work/tren.mp4 -i work/duoi.mp4 -loop 1 -i work/mat_na.png -filter_complex "[1:v]pad=1080:2250:0:330,crop=1080:1920:0:0,format=yuv420p[d];[2:v]format=gray[m];[d][m]alphamerge[a];[0:v][a]overlay=0:0,format=yuv420p" -t 3 -an work/chia_doi.mp4
```
Tính độ đẩy: đo đỉnh tóc `yToc` trên clip gốc, độ đẩy ≈ (đường chia + nửa dải mờ + 70) − yToc. `2250` = 1920 + độ đẩy.

**Thẻ 3 bước hiện dần** (mỗi dòng chữ là một file `.txt` UTF-8 để giữ đủ dấu)
```bash
F=assets/fonts/BeVietnamPro-Bold.ttf
ffmpeg -y -v error -i work/nen.mp4 -vf "drawbox=x=80:y=880:w=860:h=420:color=black@0.55:t=fill,drawtext=fontfile=$F:textfile=b1.txt:fontsize=54:fontcolor=white:x=130:y=930:enable='gte(t,0.3)',drawtext=fontfile=$F:textfile=b2.txt:fontsize=54:fontcolor=white:x=130:y=1050:enable='gte(t,1.1)',drawtext=fontfile=$F:textfile=b3.txt:fontsize=54:fontcolor=0xFFDF00:x=130:y=1170:enable='gte(t,1.9)'" -an work/the_buoc.mp4
```
PowerShell: thay `$F` bằng đường dẫn font tương đối.

**Phiếu motion giao cho AI hoặc người dựng**
```
Giây 28,4–33,0 | câu: "thấm khô, nhồi giấy, để chỗ thoáng" | mẫu: các bước
Chữ: THẤM KHÔ / NHỒI GIẤY / ĐỂ THOÁNG | nền: src/lau_tui.mp4 từ giây 2,0, không mặt người
Hiện theo từ: 28,4 / 29,9 / 31,3
```

**Tùy chọn tự động hóa (nếu máy có sẵn):** thư viện dựng đồ họa bằng HTML hoặc After Effects cho mẫu dùng nhiều lần. Kết quả vẫn phải qua Bước 4.

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Hạn mức | ≤ 3 motion, cách nhau ≥ 8 giây | Nhiều hơn |
| Đúng lúc | Hiện khi giọng nói tới từ đó | Sớm hoặc trễ quá 0,3 giây |
| Mặt người | Không chạm ở cả 3 mốc | Chạm ở một mốc |
| Vùng | Trong x 80–940, y 250–1380 | Đè phụ đề, sát mép |
| Dấu tiếng Việt | Thử chữ "Ầ Ể Ỗ" không bị xén | Mất dấu |
| Nội dung | Có trong lời duyệt | Số mới, chất liệu mới |
| Chồng lớp | Không chạy cùng lúc với chữ nhấn khác | Hai lớp đè nhau |

Mở **New Chat**, đưa 3 khung kiểm và câu lời tương ứng, hỏi: "Tắt tiếng, thẻ này nói gì? Có che thứ gì quan trọng không?"

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Dấu Ầ, Ể, Ỗ bị cắt đầu | Tăng khoảng cách dòng, không cắt khung sát chữ |
| Nền đen khi chèn file trong suốt webm | Đặt `-c:v libvpx-vp9` **trước** `-i` của file webm |
| Lộ dải đen khi đẩy người xuống | Phóng nhẹ nửa đó hoặc giảm độ đẩy |
| Ảnh da nâu chìm trên nền nâu | Làm tối nền 45–65% hoặc đổi nền khác tông |
| Clip nền ngắn hơn motion | Chọn clip dài hơn, đừng lặp |
| Màu bị áp hai lần | Clip motion đã chỉnh màu thì không áp công thức màu nữa |
