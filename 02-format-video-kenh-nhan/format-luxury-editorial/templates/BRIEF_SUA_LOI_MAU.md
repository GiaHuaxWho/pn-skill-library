# Mẫu yêu cầu sửa một lỗi kỹ thuật

Dùng khi video đã được duyệt về nội dung và thiết kế, chỉ còn một lỗi. Ví dụ dưới đây là nền bị giật.

---

**Dự án:** `./du-an/<slug>/`
**Lỗi:** cảnh nền giật như 20 fps ở giây <…>–<…>.
**Giữ nguyên:** lời, giọng, nhạc, thẻ, chữ, thứ tự cảnh.

## 1. Đo trước khi sửa

- Chép bản hiện tại thành `output/final_truoc_sua.mp4`.
- Chạy `python -X utf8 work/count_flow.py output/final_truoc_sua.mp4` để biết giây nào lặp khung.
- Xem fps gốc của từng clip nền bằng `ffprobe`. Clip 24 hoặc 25 fps bị kéo chậm là nguyên nhân hay gặp nhất.

## 2. Thứ tự ưu tiên khi sửa

1. Bỏ kéo chậm, lấy đoạn nguồn dài hơn.
2. Bật `"noi_suy": true` cho cảnh phong cảnh hoặc vật tĩnh.
3. Đổi clip khác nếu nội suy tạo bóng ma.

Không lặp lại một đoạn nguồn để kéo dài cảnh. Không nội suy cảnh có tay đang thao tác.

## 3. Đạt khi

- `count_flow.py` không còn báo giây lặp khung ngoài chỗ đứng yên có chủ ý.
- `verify.py` ĐẠT toàn bộ, thời lượng không đổi.
- Đã xem cảnh vừa sửa ở tốc độ thường. Đặt cạnh bản cũ thì thẻ và chữ không xê dịch.

Trả về bản mới, số đo trước và sau, cùng nguyên nhân thật tìm được.
