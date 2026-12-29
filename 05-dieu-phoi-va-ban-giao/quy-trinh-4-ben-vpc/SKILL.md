---
name: quy-trinh-4-ben-vpc
description: Cách tổ chức công việc với AI tại Vân Phong Các. Mặc định 1 người + 1 AI, chấm độc lập bằng New Chat; tùy chọn nâng cao là phân vai nhiều AI và kiến trúc dữ liệu 3 tầng (GitHub, Google Drive, Google Sheets).
---

# Quy trình làm việc với AI và kiến trúc dữ liệu 3 tầng

## 1. Chế độ mặc định: 1 người + 1 AI

**Mục tiêu:** một thành viên với một tài khoản AI đi trọn từ ý tưởng tới bài đăng.

**Khi nào dùng:** mọi việc hằng ngày. Chỉ chuyển sang chế độ nâng cao ở mục 2 khi việc quá lớn cho một người.

| Vai | Ai làm | Phiên chat |
|---|---|---|
| Quyết định, duyệt chữ, duyệt video | Người duyệt (PO / Leader) | Không cần |
| Viết, chuẩn bị hình, dựng | Thành viên + AI | Phiên chính |
| Chấm kịch bản, chấm video | Cùng AI đó | **New Chat**, không kèm lịch sử |

New Chat giúp AI không bênh bài vừa làm. Chỉ đưa cho nó đề bài, tiêu chí, sản phẩm và số đo.

## 2. Chế độ nâng cao (tùy chọn): Team nhiều AI (Điều phối · Phản biện/Thiết kế · Triển khai)

Không bắt buộc. Dùng khi có nhiều việc chạy song song, hoặc sản phẩm rủi ro cao cần người khác phản biện.

| Vai | Việc | Không tự làm |
|---|---|---|
| **Chủ sản phẩm (PO)** | Đặt mục tiêu, duyệt cổng, quyết định cuối | Không phải đọc hết tài liệu kỹ thuật |
| **Điều phối** | Chia việc, viết đề bài, gom kết quả, nghiệm thu đầu mối | Không ôm việc dựng hàng loạt |
| **Phản biện / Thiết kế** | Tìm lỗi, chấm độc lập, thiết kế hình ảnh | Không tự sửa bản đang chấm |
| **Triển khai** | Viết, dựng, chạy kiểm tra, đóng gói | Không ra ngoài phạm vi, không tự đăng bài |

Một AI hay một người giữ được nhiều vai, trừ hai vai Triển khai và Phản biện của cùng một sản phẩm phải ở hai phiên chat khác nhau.

### Đầu vào cần chuẩn bị (cả hai chế độ)

- Một câu mục tiêu và điều kiện hoàn thành.
- Phạm vi: được sửa gì, không được đụng gì.
- `config/workspace.example.json` chép thành `workspace.json` rồi điền theo máy mình.
- Cuốn sách của đúng việc cần làm.

## 3. Quy trình từng bước

1. **Nhận việc.** Viết mục tiêu, kênh, tuyến, hạn, điều kiện xong vào `./du-an/<slug>/de-bai.md`.
2. **Lên kế hoạch** 3–7 bước. Việc rõ ràng thì làm luôn.
3. **Viết kịch bản,** rồi mở New Chat để chấm.
4. **Cổng 1, duyệt chữ.** Người duyệt ghi vào `duyet.md`: tên, ngày, file. Chưa duyệt chữ thì chưa tạo giọng.
5. **Tạo giọng, gom hình, dựng.**
6. **Kiểm kỹ thuật:** 1080×1920, 30 fps, −12,5 LUFS, đỉnh không quá −1,5 dBTP, nhạc thấp hơn giọng 18–22 LU.
7. **New Chat chấm video,** phiên chính sửa.
8. **Cổng 2, duyệt video.** Ghi vào `duyet.md` đúng tên file.
9. **Đăng và đối soát** theo `vpc-uploader`.
10. **Đổi phiên** thì viết bàn giao theo `handoff-ban-giao-phien`.

### Kiến trúc dữ liệu 3 tầng

| Tầng | Chứa gì | Không chứa |
|---|---|---|
| GitHub | Sách, checklist, script nhẹ | Video nặng, token, đường dẫn riêng của một máy |
| Google Drive | Footage đã cắt, ảnh và clip Hàng Nhà theo SKU, clip Chị Nhạn, video mẫu | Mật khẩu, dữ liệu khách không cần thiết |
| Google Sheets | Kế hoạch, tiến độ, link đăng, KPI, tóm tắt cho người đọc | Báo cáo dài, bản sao của file gốc |

Làm một mình thì một thư mục máy có sao lưu cùng một bảng Sheets là đủ. Xong việc thì thêm một dòng tóm tắt vào Sheets.

### Luật vận hành

- Một video chỉ đăng và tính KPI một lần ở một kênh. Cùng SKU ở kênh khác phải là video khác.
- Link Facebook để đối soát lấy từ bài thật trên trang, hoặc từ Graph API nếu có quyền.
- Kênh Xưởng chỉ có Hàng Nhà.
- Không đưa API key, token, cookie lên GitHub hoặc vào chat.
- Đăng bài, xóa bài và chi tiền luôn cần Người duyệt đồng ý.

## 4. Mẫu / Ví dụ

**Đề bài:**

```markdown
Mục tiêu: 1 video A2 dài 60 giây cho Nhạn 1, đề tài "túi dính mưa".
Đầu vào: lời đã duyệt, words.json, 14 clip trong src/.
Phạm vi: chỉ ghi trong ./du-an/tui-dinh-mua/. Không đăng.
Xong khi: có output/final.mp4, đủ số đo, đã xem trọn có tiếng.
```

**Dòng duyệt trong `duyet.md`:** `2026-01-05 | CHỮ | ĐẠT | loi_thoai_chot.txt | <tên người duyệt>`

**Prompt cho New Chat:** *"Bạn chưa tham gia làm bài này. Đây là đề bài, checklist, sản phẩm và số đo. Tìm lỗi theo từng dòng checklist, mỗi lỗi kèm vị trí. Chưa sửa. Thiếu bằng chứng thì ghi 'chưa kiểm được'."*

## 5. Checklist ĐẠT / LOẠI

- [ ] Có đề bài, phạm vi và điều kiện xong.
- [ ] Chữ được duyệt trước khi tạo giọng; video được duyệt trước khi đăng.
- [ ] Phần chấm chạy ở **New Chat**, không phải phiên đã làm.
- [ ] File lưu bằng đường dẫn tương đối, người khác mở được.
- [ ] Bảng theo dõi có link thật và trạng thái đúng.

**LOẠI** khi người làm tự chấm rồi gửi duyệt, đăng khi chưa có chữ duyệt, hoặc ghi "xong" mà không có bằng chứng.

## 6. Lỗi thường gặp & Cách sửa nhanh

| Lỗi | Sửa |
|---|---|
| Hai người cùng sửa một file | Mỗi file một người giữ, ghi tên trong bảng tiến độ |
| AI chấm toàn khen | Mở phiên mới, bỏ lịch sử, yêu cầu tối thiểu 3 điểm yếu kèm vị trí |
| Việc nhỏ mà chia nhiều vai | Quay về mục 1 |
| Người duyệt phải đọc quá nhiều | Gửi file kết quả, 3 dòng tóm tắt và câu cần quyết |
| Bản duyệt khác bản đăng | Ghi đúng tên file trong `duyet.md`, sửa xong thì duyệt lại |
