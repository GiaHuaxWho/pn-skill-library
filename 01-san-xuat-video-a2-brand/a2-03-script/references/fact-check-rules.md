# Luật chứng cứ

Dùng chung cho `a2-02-research`, `a2-03-script`, `a2-04-qc-script`.

## Loại và trạng thái
| `type` | Là gì | Cách nói |
|---|---|---|
| `fact` | Dữ kiện kiểm chứng được | Nói thẳng, đúng phạm vi |
| `brand_statement` | Lời của hãng hoặc người của hãng | "Hãng kể…", "Giám đốc kỹ thuật khai…" |
| `told_story` | Chuyện nhiều người kể lại, không có chứng từ | "Người ta kể…" |
| `opinion` | Ý của Nhạn | "Nhạn thấy…", "Theo Nhạn…" |
| `craft` | Kiến thức nghề chung | Nói nhẹ, không gán cho hãng nào |

| `status` | Điều kiện | Được đọc thành lời? |
|---|---|---|
| `verified` | Có `source_refs`, đã mở nguồn | Có |
| `verified_as_told` | Đã kiểm là chuyện có được kể, không kiểm được chuyện có thật | Có, kèm "người ta kể" |
| `opinion` | Không trái nguồn | Có, nghe rõ là ý kiến |
| `craft_unverified` | Kiến thức nghề chưa có nguồn | Có, nói nhẹ, báo người duyệt |
| `disputed` | Các nguồn vênh nhau | Chỉ phần không vênh |
| `pending` | Chưa mở được nguồn | Không |

`verified` mà thiếu `source_refs` là lỗi, bước chấm lời phải trả.

## Khi ý chưa có căn cứ

- Thông tin chỉ có trong lời video gốc (`basis` là phụ đề, transcript hay summary, nhất là phụ đề tự động) thì chưa được kiểm chứng. Tự tìm nguồn. Không tìm được thì bỏ hoặc thu hẹp.
- **Claim trung tâm** (claim mà câu hỏi trung tâm hay big insight dựa vào) chưa có căn cứ thì phải kiểm tra, bỏ, hoặc thu hẹp trước khi báo cáo. Không được để câu khẳng định trong lời đọc rồi ghi "QC bổ sung link".
- Claim phụ còn chờ kiểm thì không nói khẳng định trong lời. Ghi vào `claims` với `status: "pending"` và vào `open_issues`.
- Không dùng link giả hay chỗ trống (`<link>`, `<tên nguồn>`) như nguồn thật.

## Nguồn nên dùng

- báo cáo ngành: Bain & Company, McKinsey (The State of Fashion), Deloitte…;
- báo cáo thường niên, thư gửi cổ đông, thông cáo của tập đoàn và thương hiệu: Hermès, LVMH, Kering, Chanel, Prada…;
- báo lớn và báo chuyên ngành: Reuters, Bloomberg, Financial Times, The Business of Fashion, Vogue Business, WWD…;
- trang chính thức của thương hiệu; nhà đấu giá (Christie's, Sotheby's) cho kết quả đấu giá.

Tránh dùng blog bán hàng, diễn đàn, trang bán lại làm nguồn chính. Chỉ có nguồn yếu thì ghi `type: "secondary"` và nêu trong `open_issues`.

## Số liệu

- Ghi đúng năm, thị trường, loại số (doanh thu, biên lợi nhuận hoạt động thường xuyên, biên ròng…).
- Giá đấu giá khác giá bán lẻ. Giá búa khác giá gồm phí. Hai đơn vị tiền quy đổi của cùng một kết quả phải cùng điều kiện phí (ví dụ 8,6 triệu euro gồm phí ≈ 10,1 triệu đô gồm phí).
- Không suy ra sức định giá của một hãng chỉ từ biên lợi nhuận, hay chỉ từ một món sưu tầm độc nhất.
- Làm tròn thì dùng "khoảng", "hơn". Không phóng đại. Không chắc thì không nói.

**Logic nguồn gốc** (logo, họa tiết, tên gọi, kỹ thuật). Tách ba câu hỏi, vì chúng có thể cùng đúng:

1. Thiết kế ra để làm gì (ví dụ chống hàng nhái, tưởng nhớ người cha)?
2. Chịu ảnh hưởng của trào lưu nghệ thuật nào (ví dụ Japonisme, Art Nouveau)?
3. Lấy từ nguyên mẫu cụ thể nào (ví dụ một gia huy cụ thể)?

- Một trang không nhắc một chi tiết thì chưa đủ để kết luận hãng chưa từng xác nhận. Nói đúng phạm vi: "trang lịch sử của hãng kể lý do A, không nhắc tới B".
- Ảnh hưởng của một trào lưu không chứng minh một nguyên mẫu cụ thể.
- Thiếu chứng cứ không có nghĩa là phủ định. Không biến chuyện lịch sử thành cuộc bình chọn ("mọi người tin thuyết nào?").

## Nói nguồn trong lời

- Thông tin đã kiểm chứng chắc thì nói thẳng, không mở đầu bằng "Theo…". Nguồn vẫn ghi đủ trong `sources`.
- Chỉ nêu nguồn trong lời khi cần, nói gọn, tự nhiên:
  - nguồn thứ cấp mà research yêu cầu ghi rõ, ví dụ "1stDibs kể rằng…";
  - lời kể hay phát biểu của một bên, ví dụ "giới bán lại kể…", "Hermès nói…", "chuyện chính Chanel kể…";
  - giả thuyết hoặc thông tin còn tranh cãi.


## Bốn mốc thời gian không được trộn
Tuổi hãng, tuổi kỹ thuật, tuổi sản phẩm, năm đăng video. Ví dụ sai: "60 năm, một kiểu đan" khi hãng 60 năm mà kiểu đan mới 51 năm.

## Nhận định của Nhạn
- Không phán cả chiếc túi từ một dấu hiệu (độ mềm, mùi, vân, một kiểu chỉ).
- Không viết câu tuyệt đối khi thiếu căn cứ. Thêm điều kiện: "nếu dải da quá mỏng thì…".
- Không bịa trải nghiệm hay chuyện khách.

## Ca khó
| Ca | Xử lý |
|---|---|
| Giá đấu giá | Nói rõ là giá đấu, gồm phí hay giá búa, món độc bản hay thường |
| Trang không nhắc một chi tiết | "Trang đó không nhắc", không nói "hãng chưa từng xác nhận" |
| Ảnh hưởng nghệ thuật | Không biến thành một nguyên mẫu cụ thể |
| Thắng kiện, được cấp nhãn hiệu | Nói đúng phạm vi: nước nào, loại hàng nào, mẫu nào. Ở bài mẫu về da đan: chỉ một kiểu dải 8–12 ly chéo 45 độ, ở Mỹ |
| Chuyện hay nhưng chỉ một báo kể | "Người ta kể", không làm ý trung tâm |
