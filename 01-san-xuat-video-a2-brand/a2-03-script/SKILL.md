---
name: script
description: Viết lời đọc video ngắn về thương hiệu đồ da bằng giọng Nhạn, có kiểm chứng và khung PAAST. Dùng khi research.md đã đủ nguồn, khi bước chấm lời báo lỗi, hoặc khi người duyệt yêu cầu sửa lời.
---

# SCRIPT: viết lời

## 1. Mục tiêu & Khi nào dùng
- **Dùng khi:** `research.md` đã đủ nguồn, hoặc có lệnh sửa lời.
- **Kết quả:** lời đọc 170–380 chữ (khoảng 4,1 chữ mỗi giây, đo thật; bài mẫu 235 chữ, 57 giây) kèm bảng hình.
- **Ai dùng:** 1 người + 1 AI bất kỳ. Bước này viết lời và gợi ý hình, không tìm footage, không tạo giọng, không dựng.

**Cách chạy bằng 1 AI:** viết trong cùng phiên với research. Viết xong **không tự kết luận "Đạt"**: mở **New Chat**, dán bài cho `a2-04-qc-script` chấm.

## 2. Đầu vào cần chuẩn bị
- `plan/job_spec.json`, `research/research.md`.
- `references/fact-check-rules.md`: **luôn đọc** trước khi viết.
- `references/examples.md`: câu hỏng và câu sửa, từ bài mẫu đã duyệt.
- `references/channel-config.json`: xưng hô, chữ cấm, từ sáo của kênh.
- `references/paast.md`: khi điền `paast_check`. `references/output-schema.json`: khuôn file kết quả.

## 3. Quy trình từng bước

### Bước 1. Viết hai nhịp
**Nhịp 1, kể.** Đóng research lại. Kể câu chuyện cho một người bạn 35 tuổi thích túi, trong khoảng một phút. Chọn một cú lật và để cả bài đi về phía nó.
**Nhịp 2, lọc.** Mở research. Từng câu một: ý này loại gì, nguồn nào, có nói quá phạm vi không. Sửa cho đúng mà vẫn ra lời nói.

### Bước 2. Xếp cấu trúc
| Phần | Giây | Việc |
|---|---|---|
| HOOK | 0–3 | Câu hỏi hoặc nghịch lý, đứng một mình vẫn hiểu. Không chào |
| MỞ | 3–10 | Vì sao câu hỏi đáng nghe, đang nói về ai |
| THÂN | 10–40 | Chuyện theo nhân quả, một cú lật ở khoảng giữa hoặc hai phần ba |
| GIÁ TRỊ | 40–50 | Nhạn nhìn bằng mắt thợ. Tên xưởng nhắc tối đa một lần, tự nhiên |
| CTA | 5 giây cuối | Một câu hỏi mở, dễ trả lời bằng chuyện của họ |

### Bước 3. Giữ giọng Nhạn
- Xưng "Nhạn", gọi "mọi người" hoặc "bạn". Không "em", không "anh chị", không "quý khách".
- Người trong nghề kể chuyện: thân, chắc, không dạy đời, không quảng cáo.
- Câu ngắn, mỗi câu một việc. Động từ mạnh, vật cụ thể: "da dày không lọt dưới kim" hơn "máy có hạn chế về độ dày".
- Thuật ngữ thì giải thích ngay trong câu. Không liệt kê công đoạn kiểu dạy nghề.
- Không úp mở ("bí mật lắm"), không từ sáo, không ba tính từ liền nhau, không kết bằng đạo lý.
- Viết "Thế nhưng", đừng mở câu bằng "Nhưng": giọng tạo hay nuốt mất.

### Bước 4. Bảy luật chứng cứ
1. Mỗi ý trong lời có `claim_id`, `type`, `status`, `source_refs`.
2. `verified` **bắt buộc** có nguồn. `opinion` là ý của Nhạn. `craft_unverified` là kiến thức nghề chưa có nguồn, phải nói nhẹ: "Nhạn thấy…", "thường thì…".
3. Lời hãng kể thì nói là hãng kể. Chuyện truyền miệng thì "người ta kể".
4. `pending` và `disputed` không được nói như sự thật. Ý trung tâm mà còn `pending` thì đổi góc.
5. "Theo Nhạn" không biến một dữ kiện sai thành đúng.
6. Không bịa trải nghiệm: Nhạn từng cầm, sửa, bán túi nào, khách nào kể gì.
7. Không gán số của năm này, thị trường này, loại giá này cho cái khác.

### Bước 5. Viết bảng hình
Mỗi cụm lời một hình. Cụm nào không nghĩ ra hình thật thì đổi lời, đừng để bước dựng chữa cháy.
- Hook không có mặt chị Nhạn. Chọn vật đang được hỏi, cận, đang chuyển động.
- Cảnh thợ khi kể về hãng khác: ghi `illustration_note` "Minh họa kỹ thuật chung, không phải quy trình của <hãng>".
- Không gợi túi của xưởng có kiểu gần giống kiểu đang kể.
- Hình chưa có thì ghi `missing` kèm phương án thay. Không đặt tên file như thể đã có.
- Đánh dấu 3–5 câu cho chị Nhạn nói trước máy (`host_speaks`), mỗi câu 2–5 giây, không liền nhau, trong đó có câu cuối.

### Bước 6. CTA và điều không làm
- CTA là một câu hỏi. Không like, share, follow, inbox, ghé xưởng. Không bắt chọn hai phe giả. Không hỏi thuyết nào đúng.
- Không nói giá của xưởng. Không so túi của xưởng với túi hãng. Không chê hãng khi không có nguồn. Không cổ súy hàng nhái.
- Không chép câu, mạch chi tiết hay đoạn kết của video gốc.

### Bước 7. Khi nhận lệnh sửa
- Sửa chỗ được nêu **và mọi chỗ ăn theo**: claims, cảnh, số, phát âm. Tăng số bản.
- Lời Người duyệt tự sửa là bản chốt. Không gọt, không "làm mượt". Thấy sai dữ kiện thì báo, để họ quyết.
- Lỗi nằm ở research thì ghi vào `open_issues`, đừng tự vá.

**Đầu ra:** `script/loi_thoai_nhap_vN.txt` (chỉ lời đọc) và `script/script_vN.json`.

## 4. Mẫu dùng ngay
| Cụm lời | Hình | Ghi chú |
|---|---|---|
| "Da đan thế này, có chắc hơn da nguyên tấm không?" | Cận mặt da đan, tay kéo nhẹ hai mép | HOOK, không mặt người |
| "Câu đó từng bị đem ra cãi ở cơ quan nhãn hiệu Mỹ." | Chị Nhạn nói trước máy | MỞ, `host_speaks: true` |
| "Giám đốc kỹ thuật của hãng khai: đan không làm da chắc thêm." | Tờ đơn dựng lại, dòng chữ sáng lên | Cú lật, claim C1 |
| "Có kiểu da nào nhìn qua một lần là nhớ mãi không?" | Chị Nhạn hỏi, rồi túi đứng yên | CTA |

**Prompt viết**
> Đọc SKILL.md, fact-check-rules.md và research.md. Viết nhịp 1 trước, cho tôi xem. Sau đó làm nhịp 2, xuất lời sạch và bảng hình. Ý nào không có mã nguồn thì tô đậm để tôi quyết.

## 5. Checklist tự kiểm (ĐẠT / LOẠI)
| Tiêu chí | ĐẠT | LOẠI |
|---|---|---|
| Độ dài | 170–380 chữ | Ngoài khoảng |
| 3 giây đầu | Che phần sau vẫn muốn nghe tiếp | Chào hỏi, hoặc phải biết hãng mới hiểu |
| Câu | Đọc to không vấp, không câu quá 25 chữ thiếu chỗ thở | Phải đọc lại mới hiểu |
| Mạch | Bỏ câu nào là bài hụt câu đó | Có câu bỏ đi không ai biết |
| Số, năm, tên | Đều có nguồn | Có link giả hoặc số nhớ mang máng |
| Mốc thời gian | Không trộn tuổi hãng, tuổi kỹ thuật, tuổi sản phẩm | Ghép thành một con số |
| Khớp file | `voiceover` đúng từng chữ với lời các cảnh ghép lại | Lệch chữ |
| Tên nước ngoài | Có trong `pronunciation` | Bỏ trống |

Đếm chữ: `python -c "print(len(open('script/loi_thoai_nhap_v1.txt',encoding='utf-8').read().split()))"`

Tự soát xong, mở **New Chat** cho `a2-04-qc-script` chấm rồi mới gửi Người duyệt.

## 6. Lỗi thường gặp & Cách sửa nhanh
| Lỗi | Sửa |
|---|---|
| Hook kể năm thành lập | Bắt đầu bằng câu hỏi người xem tự trả lời được |
| "Không chỉ là một chiếc túi, mà còn là biểu tượng…" | Bỏ cả câu |
| Một câu gánh hai ý | Tách đôi, mỗi câu một hình |
| "Hãng độc quyền kiểu đan" | Nói đúng phạm vi: kiểu nào, nước nào |
| CTA "chất liệu hay câu chuyện?" | Hỏi chuyện của họ: "Có kiểu da nào nhìn một lần là nhớ?" |
