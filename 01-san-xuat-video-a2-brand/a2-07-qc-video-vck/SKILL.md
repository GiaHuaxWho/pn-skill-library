---
name: qc-video-vck
description: Chấm độc lập video A2.7 đã dựng bằng bảng 10 điểm và 18 ô VCK, trước khi gửi người duyệt. Dùng trong một phiên chat MỚI, sau khi số đo kỹ thuật đã đạt.
---

# QC-VIDEO: chấm hình

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** video đã dựng xong và số đo kỹ thuật không còn lỗi.
- **Kết quả:** điểm trên thang 10, điểm 18 ô VCK, 5 cảnh yếu nhất kèm mốc giây.

**Cách chạy bằng 1 AI:** mở **New Chat** trên chính AI bạn đang dùng, chỉ đưa gói chấm ở Bước 2. AI nào nhận được mp4 và nghe được tiếng thì đưa thẳng video. Không thì đưa ảnh lưới, và bạn tự nghe phần tiếng.

## 2. Đầu vào cần chuẩn bị
- `output/final.mp4`, `voice/loi_thoai_chot.txt`, ảnh lưới của video mẫu.
- Chuẩn chấm: `references/bang-10-diem.md` và `references/vck-moc-diem.md`.

## 3. Quy trình từng bước

### Bước 1. Đo kỹ thuật
```bash
ffprobe -v error -show_entries stream=width,height,r_frame_rate:format=duration -of default=nw=1 output/final.mp4
ffmpeg -hide_banner -nostats -i output/final.mp4 -vn -af ebur128=peak=true -f null -
ffmpeg -hide_banner -nostats -i output/final.mp4 -an -vf "blackdetect=d=0.1:pix_th=0.1,freezedetect=n=0.003:d=0.3" -f null -
```
Sai khung, sai độ to, có khung đen hoặc đứng hình thì quay lại dựng, **chưa chấm**.

### Bước 2. Làm gói chấm
```bash
ffmpeg -y -v error -i output/final.mp4 -vf "fps=2,scale=216:-1,tile=8x8" -fps_mode passthrough qc/luoi_%02d.jpg
ffmpeg -y -v error -i output/final.mp4 -t 3 -vf "fps=8,scale=270:-1,tile=6x4" -frames:v 1 -update 1 qc/hook.jpg
```
Mỗi ảnh lưới 2 khung/giây, đọc từ trái sang phải: ô thứ n ứng với giây (n − 1) / 2. Mỗi tấm chứa 32 giây.

### Bước 3. Chấm
1. AI **xem ảnh trước, đọc số sau**.
2. Mỗi lỗi phải có mốc giây và thấy được trong ảnh.
3. Nghi lặp cảnh hay lệch lời thì xuất lưới 8 khung/giây đúng đoạn đó (`-ss <giây> -t 3`).
4. AI không nghe được tiếng thì ghi "Chưa xác minh âm thanh". Bạn nghe bằng loa điện thoại rồi điền.

### Bước 4. Kết luận
| Tình huống | Làm gì |
|---|---|
| Số đo kỹ thuật hỏng | Sửa, không gửi |
| Dính lỗi nặng mục B của bảng 10 điểm | Sửa trước khi gửi, dù điểm bao nhiêu |
| Dưới 8,5 | Sửa một vòng. Vẫn dưới thì gửi kèm điểm và lý do, Người duyệt quyết |
| Từ 8,5 | Gửi kèm điểm và các điểm yếu còn lại |

**Điểm không phải là duyệt.** Từng có bản được 9,1 vẫn bị trả vì chưa ai đặt cạnh video mẫu; bản được duyệt chỉ 8,7. Luôn có mục "5 cảnh yếu nhất so với mẫu".

## 4. Mẫu dùng ngay
**Prompt dán vào New Chat**
> Bạn là người chấm độc lập, không dựng video này. Đính kèm: ảnh lưới 2 khung/giây (ô n = giây (n−1)/2), ảnh hook, ảnh lưới video mẫu, lời đọc, số đo, bảng 10 điểm, mốc VCK. Xem ảnh trước. Chấm từng mục, mỗi điểm trừ ghi mốc giây và thứ nhìn thấy. Không thấy bằng chứng thì không cho quá 7. Kết bằng: tổng điểm, lỗi nặng nếu có, 5 cảnh yếu nhất so với mẫu, việc sửa theo thứ tự.

**Tin nhắn gửi Người duyệt, ba dòng**
```
1. So với bản trước: thay 3 cảnh mờ ở giây 12, 19, 33; đổi nhạc.
2. Điểm 8,6. Kỹ thuật đạt: −12,4 LUFS, đỉnh −1,9 dBTP, không đứng hình.
3. Còn yếu: cảnh giây 41 chỉ gần nghĩa; clip giây 22 lấy từ YouTube, cần bạn quyết quyền dùng.
```
Không giấu cảnh báo để lấy lượt duyệt.

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí của lượt chấm | ĐẠT | LOẠI |
|---|---|---|
| Phiên chấm | New Chat | Cùng phiên với bước dựng |
| Lỗi | Có mốc giây, thấy trong ảnh | "Nhịp hơi chậm" |
| So với mẫu | Có 5 cảnh yếu nhất | Không nhắc tới mẫu |
| Âm thanh | Đã nghe, hoặc ghi chưa xác minh | Cho điểm mà không nghe |
| Kết luận | Đủ điểm, lỗi nặng, việc sửa | Chỉ có điểm |

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| AI tả cảnh không có trong ảnh | Hỏi lại "ô số mấy", không chỉ được thì bỏ lỗi đó |
| Chấm theo số đo, bỏ qua hình xấu | Đưa ảnh trước, đưa số đo ở tin nhắn sau |
| Cảnh mờ lọt vì ảnh lưới nhỏ | Xuất riêng khung nghi ngờ ở cỡ gốc |
| Sửa vòng này sinh lỗi vòng khác | Đo kỹ thuật lại từ Bước 1 sau mỗi lần dựng |
