---
name: research
description: Tìm và kiểm chứng thông tin cho video thương hiệu đồ da A2.7. Dùng sau khi có job_spec.json. Trả về research.md mục A đến I, mọi ý có nguồn mở được.
---

# RESEARCH: tìm và kiểm chứng

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** đã có câu hỏi chính ở `plan/job_spec.json` và cần biết điều gì được phép nói.
- **Kết quả:** `research/research.md`, đủ để viết 40–90 giây lời đọc mà không phải đoán.
- **Ai dùng:** 1 người + 1 AI có khả năng mở web.

**Cách chạy bằng 1 AI:** làm trong cùng phiên với `a2-01-plan`. AI không mở được web thì bạn tự mở trang, dán đoạn nguyên văn kèm link vào chat. Đừng để AI trả lời bằng trí nhớ.

## 2. Đầu vào cần chuẩn bị
- `plan/job_spec.json` với `main_question`.
- Video gốc hoặc bài tham khảo (nếu có), ghi rõ đã xem hình hay mới đọc phụ đề.
- Luật chứng cứ đầy đủ: `a2-03-script/references/fact-check-rules.md`. Nếu chỉ tải lẻ cuốn này, dùng bảng trạng thái ở mục 4.

## 3. Quy trình từng bước
1. Viết câu hỏi chính thành **3–5 câu hỏi nhỏ** kiểm chứng được.
2. Tìm **nguồn gốc trước**, báo chí sau: hồ sơ tòa và nhãn hiệu, báo cáo thường niên, trang chính thức, nhà đấu giá, phỏng vấn người trong cuộc.
3. Mở từng trang thật. Trang không mở được thì ghi vào mục "Không mở được", không dùng làm chứng cứ.
4. Truy ngược chuyện kể: nhiều báo chép cùng một câu chuyện vẫn chỉ là một nguồn.
5. Chủ động tìm **bằng chứng ngược** với tiền đề. Ở video thử đầu tiên, cú lật hay nhất (giám đốc kỹ thuật khai đan không làm da chắc hơn) nằm trong hồ sơ pháp lý, không nằm trên báo.
6. Ghi `research.md` theo khung dưới đây.

| Mục | Nội dung |
|---|---|
| Đầu trang | Câu hỏi, kết luận một câu, ngày kiểm |
| A | Bảng nguồn: mã, link, loại (official, court, press, secondary), dùng cho ý nào. Thêm danh sách không mở được |
| B | Nội dung chính theo mạch, mỗi câu gắn mã nguồn |
| C | 3 hook gợi ý, mỗi hook ghi nguồn |
| D | Mạch thân gợi ý |
| E, F | Kết và CTA gợi ý |
| G | Chấm mức chắc của từng ý |
| H | Ý dùng được: `[supported]`, `[disputed: vì sao]`, kèm câu nói an toàn |
| I | Gói cho người viết: câu hỏi, góc, **danh sách cấm nói** |

Có video gốc thì mục A ghi link, thời lượng, đã xem hình hay mới đọc phụ đề; mục C đến F mô tả video gốc.

**Dừng và quay lại bước lập kế hoạch khi** tiền đề sai, nguồn gốc không mở được, hoặc cả bài chỉ dựa vào một blog. Nêu góc thay thế, đừng cố viết cho đủ.

## 4. Mẫu dùng ngay
```markdown
# Da đan có chắc hơn da nguyên tấm không?
Kết luận: Hãng giữ quyền kiểu đan vì nét riêng, không vì độ bền. Ngày kiểm: 2026-01-04

## A. Nguồn
| Mã | Link | Loại | Dùng cho |
|---|---|---|---|
| S1 | <link hồ sơ nhãn hiệu> | court | Lời khai của giám đốc kỹ thuật |
Không mở được: <link>, lỗi 403 ngày 2026-01-04

## H. Ý dùng được
- C1 [supported] Đan không làm da chắc thêm. Nói: "Giám đốc kỹ thuật của hãng khai…" (S1)
- C2 [disputed: chỉ một báo kể] Máy may yếu nên phải đan. Nói: "Người ta kể…"

## I. Cấm nói
- "Độc quyền kiểu đan da": hồ sơ chỉ giữ một kiểu, ở một nước.
```
| Trạng thái | Nghĩa | Được đọc thành lời? |
|---|---|---|
| `verified` | Đã mở nguồn, có mã nguồn | Có |
| `verified_as_told` | Kiểm được là chuyện có người kể, không kiểm được chuyện có thật | Có, kèm "người ta kể" |
| `disputed` | Các nguồn vênh nhau | Chỉ phần không vênh |
| `pending` | Chưa mở được nguồn | Không |

**Prompt:** *"Với từng ý ở mục B, dán nguyên văn câu trong nguồn chứng minh nó. Không có câu nguyên văn thì chuyển sang `pending`."*

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Link | Bấm vào mở được, đúng nội dung | Link đoán, chỗ trống, trang chủ chung chung |
| Ý trung tâm | Có nguồn gốc | Chỉ có nguồn chép lại |
| Phạm vi | Ghi rõ nước, năm, loại hàng | Suy rộng từ một vụ, một thị trường |
| Bằng chứng ngược | Có tìm và ghi kết quả | Không nhắc tới |
| Mục I | Có danh sách cấm nói | Bỏ trống |

Bảng này bạn tự soát. Bài sẽ được chấm độc lập ở `a2-04-qc-script` trong **New Chat**.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| AI đưa link nghe hợp lý nhưng không tồn tại | Tự bấm từng link, sai thì xóa cả ý đi kèm |
| Năm báo cùng kể nên tưởng chắc | Tìm bài gốc; cùng gốc thì tính một nguồn |
| "Trang hãng không nhắc" bị viết thành "hãng phủ nhận" | Viết đúng phạm vi: "trang đó không nhắc" |
| Phụ đề tự động nghe sai tên, sai số | Tra lại tên và số ở nguồn chữ |
