---
name: vpc-uploader
description: >
  Chuẩn bị, hẹn lịch và đối soát bài đăng Facebook/YouTube/Instagram/TikTok cho các kênh Vân Phong Các: chống đăng trùng,
  caption câu hỏi ngắn, hashtag, giờ đăng, rà caption bằng humanizer-tieng-viet, ghi link và KPI. Không dựng/sửa video.
---

# Đăng video và đối soát

## 1. Mục tiêu & Khi nào dùng

Đưa đúng video đã duyệt lên đúng kênh, đúng giờ, không trùng, rồi ghi link để đối soát.

**Dùng khi** video đã có chữ duyệt. **Không** dựng, sửa video, không tự xóa hay đăng lại bài ít view.

**Cách chạy bằng 1 AI:** AI soạn caption, kiểm trùng và lập phiếu đăng. Bạn bấm đăng trên trang quản trị của từng nền tảng. Kiểm phiếu bằng **New Chat**. Đăng bài là việc không rút lại sạch được, nên chỉ làm đúng danh sách Người duyệt đã chốt.

Kênh: Nhạn 1, Nhạn 2, Nhạn 3 và Kênh Xưởng (đang hoạt động — chỉ đăng 100% Hàng Nhà VPC). Bài ảnh hằng ngày theo cuốn `fb-bai-dang-anh-hang-ngay`.

## 2. Đầu vào cần chuẩn bị

Trong `./du-an/<slug>/`:

- `output/final.mp4` và `output/thumbnail.png`.
- `duyet.md` có tên người duyệt, ngày, tên file được duyệt.
- Mã bài, kênh, tuyến, mã SKU nếu có, câu hook.
- Lịch đăng từ `vpc-planner`.
- Bảng theo dõi: mã bài, tên file, SKU, kênh, nền tảng, ngày giờ, link, tính KPI.

## 3. Quy trình từng bước

### Bước 1. Kiểm file

```bash
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of default=nw=1 output/final.mp4
```

Cần 1080×1920, 30 fps, có tiếng. Xem trọn video một lượt và so với tên file trong `duyet.md`. File xuất lại sau khi duyệt là file chưa duyệt.

### Bước 2. Chống đăng trùng

So với bảng theo dõi, bài đã đăng trên kênh và bài đang hẹn giờ. Trùng tên, trùng lời, cùng cảnh cùng SKU, hoặc cùng video đổi tên đều tính là trùng. **Trùng thì dừng và hỏi Người duyệt.**

### Bước 3. Viết caption

- Dòng đầu, cũng là tiêu đề YouTube: **một câu hỏi ngắn** bám nội dung video. Lời thoại hoặc chi tiết để phía dưới.
- Xưng "Nhạn", gọi "bạn / mọi người". Không giá, không bịa chuyện khách, thâm niên, số liệu.
- Hashtag tối đa **5 thẻ**: mã tuyến (`#a1`…`#a4`), tên kênh, chủ đề. **Không dùng `#KenhXuong`, `#VanPhongCac`, `#VPC`** (cả video lẫn bài ảnh).
- Facebook và YouTube không dùng caption giống hệt nhau.
- Rà bằng `humanizer-tieng-viet`, chế độ Nhúng. Hay gặp: màn dạo đầu ("Chuyện hơi trớ trêu là…"), "không chỉ… mà còn", lời khen chung ("tinh tế", "chỉn chu"), dấu ";" nối câu. Luật kênh thắng gợi ý của humanizer.

### Bước 4. Hẹn giờ

| Nền tảng | Nơi hẹn |
|---|---|
| Facebook, Instagram | Meta Business Suite → Công cụ lập kế hoạch |
| YouTube | YouTube Studio → Tạo → Tải video lên → Lên lịch |
| TikTok | TikTok Studio trên máy tính → Tải lên → Lên lịch |

- Cộng thêm 10–25 phút lẻ vào giờ định sẵn để các bài không lên cùng phút.
- Cùng một video có lịch cho hai nền tảng của **cùng kênh** thì Facebook lên trước YouTube khoảng 5 phút. Việc này không tạo thêm lượt KPI.
- Số bài mỗi ngày theo lịch đã chốt, không tự tăng.
- Chọn đúng trang, đúng múi giờ, đúng ảnh bìa. Chụp màn hình xem trước.

### Bước 5. Đối soát sau đăng

1. Mở link trên điện thoại: hình, tiếng, bìa, caption.
2. Ghi link và giờ lên thật vào bảng. Không tự đoán link.
3. Chuyển trạng thái dự án thành "đã đăng".
4. Lấy số ở mốc 72 giờ để giao `vpc-analyst`.

### Luật KPI

- **Một video chỉ đăng và tính KPI một lần ở một kênh.** Cùng SKU ở kênh khác phải là video khác.
- KPI là mức tối thiểu. Bài kiến thức và bài ngoài KPI vẫn đăng theo lịch, không điền vào bảng KPI.
- Link Facebook lấy từ chính bài trên trang. Có quyền Graph API thì lấy từ API để đối soát hàng loạt; không có thì mở bài và chép link gốc.

### Tùy chọn tự động hóa (nếu máy có sẵn)

Script đăng qua API phải có chế độ chạy thử. Chạy thử trước, đối chiếu kênh, giờ, file, caption, rồi mới bật đăng thật. Gặp lỗi mạng thì kiểm bài đã lên chưa trước khi gửi lại. Token để ngoài repo, không in ra màn hình hay dán vào chat.

## 4. Mẫu / Ví dụ

**Phiếu đăng:**

| Mục | Nội dung |
|---|---|
| Mã bài, kênh | N1-01, Nhạn 1 - Xưởng Da Thủ Công |
| File đã duyệt | `./du-an/<slug>/output/final.mp4`, duyệt ngày <…> |
| SKU, tuyến, KPI | <mã>, A4, có |
| Dòng đầu | "Túi này bỏ vừa laptop không?" |
| Caption | "Nhạn thử với máy 14 inch, thêm sạc và cuốn sổ. Bạn hay mang gì đi làm?" |
| Hashtag | `#a4 #nhannhan #dodathucong #tuida` |
| Facebook | <ngày>, 19:43 |
| YouTube | <ngày>, 19:48 |
| Kiểm trùng | Không trùng, kiểm lúc <…> |
| Link sau đăng | <điền sau> |

**Prompt dùng ngay:** *"Đây là lời thoại, thông tin bài và danh sách đã đăng. Kiểm trùng, viết dòng đầu là câu hỏi ngắn, hai caption khác nhau cho Facebook và YouTube, tối đa 5 hashtag. Chỉ dùng chi tiết có trong lời. Trả về phiếu đăng."*

## 5. Checklist ĐẠT / LOẠI

Mở **New Chat**, dán phiếu đăng, lời thoại và bảng đã đăng. Yêu cầu trả ĐẠT hoặc LOẠI cho từng dòng.

- [ ] Tên file khớp `duyet.md` và không xuất lại sau khi duyệt.
- [ ] Đã so trùng đủ ba nơi.
- [ ] Dòng đầu là câu hỏi và video có trả lời.
- [ ] Không giá, không chi tiết ngoài video, tối đa 5 hashtag.
- [ ] Đúng kênh, giờ, bìa. Hai nền tảng không lên cùng phút.
- [ ] Video này chưa tính KPI ở kênh nào khác.
- [ ] Sau đăng đã mở link thật và ghi vào bảng.

**LOẠI** khi thiếu bằng chứng duyệt, nghi trùng mà chưa hỏi, sai kênh, hoặc Kênh Xưởng có hàng ngoài.

## 6. Lỗi thường gặp & Cách sửa nhanh

| Lỗi | Sửa |
|---|---|
| Hẹn xong mới thấy caption sai | Sửa trên bài hẹn sau khi báo Người duyệt, chụp lại phiếu |
| Bấm đăng bị lỗi mạng | Tải lại trang, tìm bài trong danh sách trước khi đăng lần nữa |
| Đăng nhầm kênh | Báo ngay Người duyệt, không tự xóa rồi đăng lại |
| Bìa bị cắt đầu chữ | Đặt chữ trong vùng an toàn, xem trước trên điện thoại |
| Caption quá dài, câu hỏi bị chìm | Đưa câu hỏi lên dòng đầu, cắt phần dạo |
| Một video có hai dòng KPI | Giữ dòng của kênh đăng chính, xóa dòng thừa trong bảng |
