---
name: "pt-video"
description: "Phân tích ngược một video tham khảo: từng shot quay thật hay AI/3D/code/quay màn hình, lớp phụ đề–sticker, âm thanh, nhịp dựng và cách làm lại. Dùng khi người dùng gửi video và hỏi làm thế nào, có phải AI, làm lại ra sao."
---

# Phân tích ngược một video tham khảo (REA)

## 1. Mục tiêu & Khi nào dùng

Trả lời được video đó làm bằng cách nào và mình học được gì, có bằng chứng theo từng giây.

**Dùng khi** có một video đối thủ, một video đang lên, hoặc video của kênh nhà thắng hay thua bất thường. **Không dùng** để so số liệu cả kênh (việc của `vpc-analyst`) hay soi nhiều kênh cùng lúc (`vpc-researcher`).

**Cách chạy bằng 1 AI:** dán file này cho Claude, ChatGPT hoặc Gemini, rồi gửi kèm ảnh lưới và ảnh hook tạo ở bước 2. AI không xem được video vẫn phân tích được từ ảnh, nhưng phải ghi rõ là chưa nghe tiếng. Bước chấm chéo thì mở **New Chat**.

Sáu câu phải trả lời:

1. **Hình của từng shot từ đâu ra?** Quay thật, trích phim, video AI, người ảo, 3D, hoạt hình 2D, stop-motion, đồ họa dựng bằng code hoặc template, quay màn hình, ảnh tĩnh đẩy máy, hay khung đứng yên. Shot quay thật thì xem thêm có bị AI sửa không: đổi mặt, nhép miệng, thay nền, làm đẹp.
2. **Lớp phủ có gì?** Phụ đề (vị trí, màu, viền, chữ nhấn, kiểu hiện), tiêu đề, nhãn bám vật, sticker, ảnh chèn, tiếng đi kèm chữ.
3. **Phần nào là tư liệu thật?** Muốn làm lại thì phải có file gốc nào. Sản phẩm, logo, người thật là thứ cần chuẩn bị.
4. **Âm thanh làm thế nào?** Giọng người hay TTS, nhạc loại gì, tiếng động ở giây nào, cắt có khớp nhịp không.
5. **Nếu quay thật thì quay ra sao?** Cỡ cảnh, góc máy, cầm tay hay chân máy, hướng và độ gắt của sáng, màu, nhịp cắt.
6. **Mình làm lại thế nào?** Mỗi shot một hướng làm cụ thể bằng nguồn của mình.

Không chắc thì ghi **"cần xác nhận"** và nói còn thiếu gì. "Nghiêng về AI khoảng 70%, chưa đủ căn cứ" tốt hơn một câu chắc nịch mà sai.

## 2. Đầu vào cần chuẩn bị

- File video tham khảo, hoặc link kèm quyền tải để nghiên cứu. Để ở `./du-an/<slug>/ref/ref.mp4`.
- Số liệu nhìn thấy: view, like, bình luận, chia sẻ, ngày đăng, ngày xem số.
- Câu hỏi chính: muốn học hook, nhịp, cách quay hay cách kể.
- `ffmpeg` và `ffprobe`. Không có thì xem trên trình duyệt và chụp màn hình ở các giây 0; 1; 2; 3; 4,5; 6, sau đó cách đều 3 giây.

File tải về chỉ để xem. Không đưa hình của người khác vào video kênh nhà.

## 3. Quy trình từng bước

### Bước 1. Đo thông số

```bash
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate:format=duration -of default=nw=1 ref.mp4
```

### Bước 2. Tách khung để nhìn

```bash
# 6 khung hook trong 6 giây đầu (video 30 fps)
ffmpeg -v error -y -i ref.mp4 -vf "select='eq(n,3)+eq(n,30)+eq(n,60)+eq(n,90)+eq(n,135)+eq(n,180)',scale=270:-1,tile=6x1" -frames:v 1 -fps_mode vfr -update 1 hook.jpg
# lưới 18 khung cả bài: thay 2.9 bằng (độ dài video chia 18)
ffmpeg -v error -y -i ref.mp4 -vf "fps=1/2.9,scale=270:-1,tile=6x3" -frames:v 1 -update 1 luoi.jpg
# phóng một đoạn nghi ngờ: 1 giây, 10 khung
ffmpeg -v error -y -ss 12.3 -t 1 -i ref.mp4 -vf "fps=10,scale=360:-1,tile=5x2" -frames:v 1 -update 1 soi_12s.jpg
```

### Bước 3. Tìm điểm cắt và tách tiếng

```bash
ffmpeg -hide_banner -i ref.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2> cat_canh.txt
ffmpeg -v error -y -i ref.mp4 -vn -ac 1 -ar 16000 tieng.wav
```

Trong `cat_canh.txt`, mỗi số sau `pts_time:` là một điểm cắt. Hòa cảnh mềm thường bị bỏ sót, nên đối chiếu lại với ảnh lưới. Nghe trọn bài ít nhất một lần, ghi lời theo giây.

### Bước 4. Lập bảng từng shot

Cột "nhìn thấy" chỉ ghi điều có thật trên ảnh. Suy luận để ở cột riêng kèm căn cứ.

### Bước 5. Nhận diện nguồn hình

| Dấu hiệu | Nghiêng về |
|---|---|
| Hạt nhiễu đổi theo khung, rung tay tự nhiên, chữ và người ở xa bình thường | Quay thật |
| Vật biến dạng nhẹ, tay hoặc chữ lỗi, da quá mịn, máy trôi mượt | Video AI |
| Mặt chính diện, máy đứng yên, chỉ miệng và đầu động | Người ảo hoặc nhép miệng |
| Chất liệu sạch, hình khối ổn định tuyệt đối | 3D |
| Mảng phẳng, chữ lớn sắc nét, nền đứng im từng điểm ảnh | Đồ họa code hoặc template |
| Nền sáng, chữ nhỏ dày, có nút và thanh cuộn | Quay màn hình |
| Cả khung phóng to như một khối cứng | Ảnh tĩnh đẩy máy |
| Khung ngang kẹp viền đen, diễn viên nhận ra được | Trích phim |

**Cặp hay nhầm:**

- *Quay thật và AI:* nhìn tay, chữ, nếp vải, nước, chỗ hai vật chạm nhau. Phải mở từng khung, không đoán theo "cảm giác đẹp".
- *3D và AI kiểu 3D:* 3D giữ hình khối qua mọi khung, AI thì bề mặt nhấp nháy.
- *Ảnh tĩnh đẩy máy và AI đẩy chậm:* AI thường có cử động nhỏ như thở, chớp mắt.
- *Đồ họa code và ảnh chụp màn hình:* code có chữ to và chuyển động vào; ảnh chụp có chữ nhỏ và nút bấm.
- *Stop-motion và AI:* stop-motion giật cục nhưng chất liệu giữ nguyên.

Mất thông tin file không phải bằng chứng "không phải AI", vì nền tảng thường xóa thông tin đó.

### Bước 6. Đọc cách quay, âm thanh, mạch kể

- **Sáng:** hướng chính, gắt hay mềm, có sáng viền không, nóng hay lạnh. Clip bị nén mạnh làm vùng tối đậm hơn thật.
- **Đồ da:** cận tay cắt, lạng, đục, khâu, sơn cạnh ở giây nào, dài bao lâu; thành phẩm chụp dưới ánh sáng gì. Tách cảnh quay tại xưởng với tư liệu ngoài.
- **Nhạc:** kho có sẵn hay AI tạo thường không biết chắc, ghi "cần xác nhận".
- **Mạch kể:** gắn mỗi đoạn một vai: kéo chú ý, bối cảnh, bằng chứng, bước lật, kết luận, kêu gọi.

### Bước 7. Rút ra điều dùng được

Mỗi điều học được phải chỉ về một giây cụ thể. Tách ba phần: **học**, **không học** (rẻ tiền, bịa thông số, lạc thương hiệu), **cần quay thêm**. Shot quay thật thì ghi cách quay lại; không thay cảnh chế tác da bằng hình AI.

### Tùy chọn tự động hóa (nếu máy có sẵn)

Công cụ mã nguồn mở [rea-video](https://github.com/JuneYaooo/rea-video) tự tách shot, phụ đề và âm thanh. Cài theo hướng dẫn trong repo đó, chạy `rea-video --help` để xem lệnh của bản đang cài. Kết quả máy chỉ là gợi ý, vẫn phải nhìn lại từng khung theo bước 5. Chức năng tạo lại video bằng AI có thể tính phí, chỉ dùng khi Người duyệt đồng ý.

## 4. Mẫu / Ví dụ

**Bảng shot:**

| # | Giây | Nhìn thấy | Lớp phủ | Suy luận và căn cứ | Vai | Làm lại bằng |
|---|---|---|---|---|---|---|
| 1 | 0–1,2 | Cận lưỡi dao chạm mép da đỏ | Chữ vàng 2 dòng | Quay thật, rung tay, hạt nhiễu đổi | Kéo chú ý | Quay cận tại xưởng, đèn bên trái |
| 2 | 1,2–3,0 | Ví hoàn chỉnh xoay | Không | Quay thật, bàn xoay | Bối cảnh | Bàn xoay, ví Hàng Nhà |

**Bản trả kết quả:**

1. Kết luận một câu.
2. Đã xem gì, chưa xem hoặc chưa nghe gì.
3. Mạch kể theo giây.
4. Bảng shot.
5. Cách quay, sáng, dựng, lớp phủ, âm thanh.
6. Tư liệu thật cần có.
7. Học gì, không học gì, 3 ý video cho kênh nhà.
8. Điểm chưa chắc.

**Prompt dùng ngay:** *"Đây là ảnh hook, ảnh lưới và lời theo giây của một video tham khảo. Làm theo SKILL.md: lập bảng shot, tách điều nhìn thấy với điều suy luận, chỗ nào không chắc ghi 'cần xác nhận'. Cuối cùng đề xuất 3 ý cho kênh <tên kênh> bằng footage đồ da thật."*

## 5. Checklist ĐẠT / LOẠI

Mở **New Chat**, dán bản phân tích và ảnh lưới, yêu cầu AI tìm câu nào không có căn cứ.

- [ ] Đủ 6 câu trả lời ở mục 1.
- [ ] Shot nào cũng có mốc giây; tổng thời gian khớp độ dài video.
- [ ] Kết luận "AI" hoặc "quay thật" có ít nhất một dấu hiệu nhìn được.
- [ ] Ghi rõ phần chưa xem, chưa nghe, và ngày lấy số liệu.
- [ ] Ý đề xuất làm được bằng nguồn của nhà hoặc ghi "cần quay".

**LOẠI** khi bịa đã xem, chép nguyên kịch bản đối thủ, lấy hình của họ vào video nhà, hoặc coi một video là đủ chứng minh công thức.

## 6. Lỗi thường gặp & Cách sửa nhanh

| Lỗi | Sửa |
|---|---|
| Phân tích theo cảm giác | Thêm giây và ảnh khung cho từng nhận định |
| Báo quá ít điểm cắt | Hạ ngưỡng `0.3` xuống `0.2`, xem lại chỗ hòa cảnh trên ảnh lưới |
| Ảnh hook thiếu ô | Video không phải 30 fps. Nhân số khung với fps thật chia 30 |
| Gộp hai người thành một | Phóng ảnh mặt, trang phục, tay ở từng shot |
| Kết luận nhạc do AI tạo | Đổi thành "cần xác nhận", ghi tên bài nếu nền tảng có hiện |
| Đề xuất lạc kênh | Đọc lại `nhan-core`, bỏ ý không có đồ da thật |
