---
name: handoff
description: Tóm tắt phiên làm việc hiện tại thành một bản bàn giao ngắn để phiên chat mới, AI khác hoặc người khác làm tiếp mà không phải hỏi lại.
argument-hint: "Phiên sau sẽ làm việc gì?"
disable-model-invocation: true
---

# Bàn giao phiên làm việc

## 1. Mục tiêu & Khi nào dùng

Người nhận mở bản bàn giao là biết: đang làm gì, tới đâu, file ở đâu, bước kế tiếp là gì.

**Dùng khi** cuộc trò chuyện đã dài và AI bắt đầu quên, khi nghỉ giữa chừng, khi đổi người hoặc đổi AI, và khi mở phiên mới để chấm độc lập.

**Cách chạy bằng 1 AI:** dán file này vào cuối phiên cũ, để AI viết bản bàn giao, rồi mở **New Chat** trên cùng AI và dán bản đó. Không cần tài khoản thứ hai.

## 2. Đầu vào cần chuẩn bị

- Mục tiêu của phiên sau, một câu.
- Danh sách file đã tạo hoặc sửa, đường dẫn tương đối.
- Điều Người duyệt đã chốt, càng gần nguyên văn càng tốt.
- Kết quả kiểm tra: lệnh đã chạy, kết quả, phần chưa chạy.

## 3. Quy trình từng bước

1. **Chốt trạng thái.** Mỗi việc ghi một trong ba chữ: xong, đang dở, chưa làm. "Xong" phải có bằng chứng.
2. **Tách ba loại thông tin:** đã chốt, đã kiểm được, còn phỏng đoán.
3. **Ghi file thay vì chép lại nội dung.** Kế hoạch, kịch bản, báo cáo đã có file thì chỉ dẫn đường dẫn.
4. **Ghi bước kế tiếp** đủ cụ thể để làm ngay: mở file nào, làm gì, xong khi nào.
5. **Nêu cuốn sách cần đọc,** tối đa 3 cuốn.
6. **Xóa thông tin nhạy cảm:** mật khẩu, API key, token, cookie, số điện thoại, tên khách.
7. **Lưu** vào `./du-an/<slug>/BAN_GIAO.md`. Không có dự án thì lưu ở thư mục tạm của máy.
8. **Thử bản bàn giao.** Mở New Chat, dán vào và hỏi: "Bạn hiểu việc kế tiếp là gì, còn thiếu gì?" Trả lời sai thì sửa bản bàn giao.

Giữ trong một trang, khoảng 300–500 từ. Phiên sau chỉ để chấm QC thì đưa đề bài, tiêu chí và sản phẩm; không đưa lời tự khen hay lý do bào chữa của phiên cũ.

## 4. Mẫu / Ví dụ

```markdown
# Bàn giao: <tên việc> · <ngày giờ>
**Mục tiêu phiên sau:** <một câu>
**Trạng thái:** <xong / đang dở / chưa làm>

## Đã chốt với Người duyệt
- <điều đã chốt>

## Đã làm và bằng chứng
- <việc> → <file> → <lệnh hoặc cách kiểm, kết quả>

## Còn dở, chưa kiểm
- <việc>, vì sao

## Bước kế tiếp
1. Mở <file>, làm <việc>, xong khi <điều kiện>.

## Không được làm
- <ranh giới, ví dụ: chưa đăng bài>

## Sách cần đọc
- <tên thư mục cuốn sách>
```

**Ví dụ bước kế tiếp tốt:** "Mở `voice/words.json`, sửa mốc chữ 'mép' ở giây 12,4, chạy lại lệnh trộn tiếng. Xong khi phụ đề khớp miệng."

**Prompt dùng ngay:** *"Viết bản bàn giao cho phiên này theo SKILL.md. Phiên sau sẽ dựng phần hình. Tách điều đã chốt với điều bạn đoán. Chỗ chưa kiểm thì ghi 'chưa kiểm'."*

## 5. Checklist ĐẠT / LOẠI

- [ ] Đọc dưới 2 phút, hiểu được khi không xem cuộc trò chuyện cũ.
- [ ] File nào nêu ra cũng tồn tại.
- [ ] Việc ghi "xong" đều có bằng chứng.
- [ ] Có bước kế tiếp và điều kiện xong.
- [ ] Không có mật khẩu, token, thông tin khách.
- [ ] Đã thử bằng **New Chat** và AI mới nói lại đúng việc.

**LOẠI** khi ghi xong mà chưa kiểm, giấu lỗi còn tồn, hoặc trộn phỏng đoán vào phần đã chốt.

## 6. Lỗi thường gặp & Cách sửa nhanh

| Lỗi | Sửa |
|---|---|
| Bản bàn giao dài như chép cả cuộc chat | Bỏ diễn biến, chỉ giữ kết quả và bước kế tiếp |
| AI mới làm lại từ đầu | Ghi rõ phần đã duyệt, không làm lại |
| AI mới tự ý đăng hoặc sản xuất | Thêm mục "Không được làm" |
| Đường dẫn chỉ đúng trên một máy | Đổi sang đường dẫn tương đối `./du-an/<slug>/` |
| Phiên chấm bị thiên vị | Bỏ lời tự đánh giá của phiên cũ |
