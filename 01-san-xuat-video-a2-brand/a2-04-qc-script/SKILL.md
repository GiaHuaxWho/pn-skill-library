---
name: qc-script
description: Chấm độc lập kịch bản video A2.7 trước khi gửi người duyệt. Dùng trong một phiên chat MỚI, ngay sau khi có bản nháp. Trả PASS hoặc FIX kèm điểm C1 đến C6.
---

# QC-SCRIPT: chấm lời

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** vừa có bản nháp lời, trước khi gửi Người duyệt.
- **Kết quả:** `PASS` hoặc `FIX`, điểm C1–C6, danh sách lỗi kèm hướng sửa.

**Cách chạy bằng 1 AI:** mở **New Chat** trên chính AI bạn đang dùng. Không cần tài khoản thứ hai. Chỉ dán file, **không dán lời giải thích của người viết**, không dán đoạn chat cũ. AI nào có bộ nhớ chéo giữa các phiên thì dùng chế độ chat tạm.

## 2. Đầu vào cần chuẩn bị
- `research/research.md`
- `script/loi_thoai_nhap_vN.txt` và `script/script_vN.json`
- Luật chứng cứ: `a2-03-script/references/fact-check-rules.md`

## 3. Quy trình từng bước

### Bước 1. Kiểm bằng quy tắc cứng
Dính một điều là trả `FIX` ngay, chưa cần chấm điểm:
- Ngoài khoảng 170–380 chữ.
- Xưng hô sai: có "em", "anh chị", "quý khách" trong lời Nhạn.
- Có giá, khuyến mãi, "mua ngay", kêu gọi follow hoặc inbox.
- Có ý `verified` mà `source_refs` trống.
- `voiceover` không khớp từng chữ với lời các cảnh ghép lại.
- Không kết bằng một câu hỏi có dấu "?".

Kiểm khuôn JSON (tùy chọn): `check-jsonschema --schemafile output-schema.json script_vN.json`, file khuôn nằm ở `a2-03-script/references/output-schema.json`.

### Bước 2. Đọc như người xem
Đọc **chỉ lời**, một lần, tốc độ nói. Ghi lại:
- Sau 3 giây có muốn nghe tiếp không, vì sao.
- Câu nào phải nghe lại mới hiểu.
- Kể lại bài trong một câu. Không kể được thì bài chưa có ý.

### Bước 3. Đối chiếu nguồn
Lấy từng ý trong lời, mở `research.md` xem mã nguồn có nói đúng thế không: đúng người nói, năm, nước, phạm vi.
**Sai dữ kiện, vượt phạm vi, hoặc `verified` không nguồn: FIX, bất kể điểm.**

### Bước 4. Chấm C1–C6, thang 10
| Mã | Hỏi | 5 | 7 | 9 |
|---|---|---|---|---|
| C1 Hook | Câu đầu có níu không? | Đúng chủ đề, nghe quen | Tò mò, cần câu hai mới rõ | Một câu, người ngoài nghề cũng muốn biết đáp án |
| C2 Insight | Chạm điều người xem để tâm? | Kiến thức đúng nhưng xa họ | Gỡ một hiểu lầm | Gỡ hiểu lầm mà chính họ đang tin |
| C3 Cảm xúc | Có khoảnh khắc "ồ"? | Đều đều | Có cú lật nhưng báo trước | Cú lật bất ngờ, hợp lý khi nghĩ lại |
| C4 Bình luận | Câu cuối dễ trả lời không? | Hỏi chung chung | Trả lời được bằng một từ | Gợi họ kể chuyện của mình |
| C5 Câu nhớ | Có câu nào lặp lại được? | Không | Có nhưng dài | Ngắn, đúng ý cả bài |
| C6 Đúng kênh, đáng tin | Nghe ra Nhạn không, có bằng chứng không? | Ai đọc cũng được | Đúng giọng, bằng chứng mờ | Đúng giọng, bằng chứng cụ thể, nói rõ giới hạn |

Chấm chặt. Bài mẫu qua vòng đầu chỉ 6,25, vòng cuối 6,8. Mọi ô 8–9 ngay vòng đầu nghĩa là đang chấm dễ.

### Bước 5. Kết luận
- Trung bình ≥ 6,5, không ô nào dưới 5, không lỗi dữ kiện: `PASS`, gửi Người duyệt ở Cổng 1.
- Còn lại: `FIX`, tối đa 2 vòng, mỗi vòng một New Chat. Vẫn hỏng thì đề nghị **đổi góc**, đừng vá câu.
- Không tự viết lại bài. Lời Người duyệt đã sửa tay thì chỉ báo lỗi dữ kiện, không chấm câu chữ.

## 4. Mẫu dùng ngay
**Prompt dán vào New Chat**
> Bạn là người chấm độc lập, không viết bài này. Đính kèm: research.md, lời nháp, script JSON, luật chứng cứ. Làm đúng 5 bước trong SKILL.md. Đọc lời trước, xem nguồn sau. Mỗi lỗi ghi: câu nguyên văn | vấn đề | hướng sửa. Không khen chung chung, không viết lại bài. Cuối cùng xuất JSON theo mẫu.

**`script/qc_script.json`**
```json
{
  "vong": 1,
  "ban": "v3",
  "diem": {"C1": 7, "C2": 6, "C3": 6, "C4": 7, "C5": 6, "C6": 7},
  "trung_binh": 6.5,
  "ket": "PASS",
  "loi": [{"cau": "…", "van_de": "Nói rộng hơn nguồn S1", "huong_sua": "Thêm 'ở Mỹ'"}],
  "khong_theo_nguoi_cham": []
}
```
`khong_theo_nguoi_cham`: điều người viết giữ lại và lý do.

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí của lượt chấm | ĐẠT | LOẠI |
|---|---|---|
| Phiên chấm | New Chat, chỉ có file | Cùng phiên với người viết |
| Bằng chứng | Mỗi lỗi trích nguyên văn câu | "Nên hấp dẫn hơn" |
| Đối chiếu nguồn | Đã xem từng ý | Chỉ xem ý chính |
| Điểm | Có ô thấp, có lý do | Ô nào cũng 8–9 |

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| AI khen cả bài | Yêu cầu nêu 3 câu yếu nhất trước khi cho điểm |
| AI tự viết lại lời | Nhắc: chỉ chấm, người viết sửa |
| Chấm hai lần ra hai điểm lệch xa | Tin phần lỗi có trích dẫn, bỏ qua chênh dưới 1 điểm |
| Sửa theo người chấm làm mất giọng Nhạn | Giữ câu, ghi lý do vào `khong_theo_nguoi_cham` |
