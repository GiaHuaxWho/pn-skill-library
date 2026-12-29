# Tủ Sách Skill P&N — Vân Phong Các (`pn-skill-library`)

> **Tủ sách quy trình & khuôn mẫu sản xuất nội dung của Vân Phong Các (P&N).** Một người với một tài khoản AI (Claude, ChatGPT hoặc Gemini) là dùng được.  
> Mỗi thư mục là một **"gáy sách"** (`SKILL.md` + tài liệu kèm theo). Video/footage nặng nằm riêng trên Google Drive; bảng theo dõi nằm trên Google Sheets.

## Bắt đầu nhanh cho 1 người + 1 AI (3 bước)

1. **Tải một cuốn.** Tìm cuốn hợp việc trong mục lục bên dưới, rồi tải lẻ bằng `lay-sach.ps1` (xem mục kế tiếp). Không quen PowerShell thì trên GitHub bấm **Code → Download ZIP**.
2. **Tạo cấu hình của bạn.** Chép `config/workspace.example.json` thành `workspace.json` trong thư mục dự án, sửa kênh, thư mục và mã giọng đọc. Không ghi mật khẩu hay token vào đây.
3. **Giao cho AI.** Dán `SKILL.md`, `workspace.json` và nguyên liệu vào một phiên chat, rồi nhắn: *"Làm theo SKILL.md này. Thiếu đầu vào nào thì hỏi tôi trước khi làm."* File trong `references/` thì gửi kèm khi sách nhắc tới.

**Bước chấm (QC):** mở **New Chat** trên chính AI đó, dán checklist cùng sản phẩm. Không cần tài khoản thứ hai.

Một video thường đi theo thứ tự: `vpc-planner` → `nhan-core` + `nhan-content` → cuốn của tuyến (`nhan-a1`…`nhan-a4`) → `vpc-uploader`. Video thương hiệu A2.7 dùng trọn ngăn 01.

## Cách lấy 1 cuốn sách về máy (tải lẻ, không cần kéo cả tủ)

Cần cài Git trên máy. Lần đầu, tải riêng file `scripts/lay-sach.ps1` từ GitHub về một thư mục, mở PowerShell tại đó và chạy:

```powershell
# Tải 1 cuốn lẻ (ví dụ: skill viết kịch bản A2.7)
.\lay-sach.ps1 -Path "01-san-xuat-video-a2-brand/a2-03-script"

# Hoặc tải trọn cả 1 ngăn (ví dụ: trọn bộ 7 cuốn A2.7 Thương hiệu)
.\lay-sach.ps1 -Path "01-san-xuat-video-a2-brand"
```

Sách nằm trong `.\pn-skills\`, kèm `config\workspace.example.json`. PowerShell chặn script thì chạy `powershell -ExecutionPolicy Bypass -File .\lay-sach.ps1 -Path "..."`.

AI có thư mục skill riêng thì chép cả thư mục cuốn sách vào đó. Nếu không, mở thẳng `SKILL.md` cho AI đọc.

---

## Mục lục 5 Ngăn · 30 Cuốn Sách

### Ngăn 01 · `01-san-xuat-video-a2-brand/` — Quy trình 7 bước Video Thương hiệu A2.7
| Gáy sách | Dùng để làm gì | Ai nên dùng |
|---|---|---|
| [`a2-01-plan`](01-san-xuat-video-a2-brand/a2-01-plan/SKILL.md) | Điều phối video thương hiệu, lập `job_spec`, đo video mẫu | Leader / Điều phối |
| [`a2-02-research`](01-san-xuat-video-a2-brand/a2-02-research/SKILL.md) | Tìm và kiểm chứng sự thật nguồn gốc thương hiệu | Researcher / AI |
| [`a2-03-script`](01-san-xuat-video-a2-brand/a2-03-script/SKILL.md) | Viết lời đọc giọng Nhạn chuẩn PAAST + bảng hình | Biên kịch / AI |
| [`a2-04-qc-script`](01-san-xuat-video-a2-brand/a2-04-qc-script/SKILL.md) | Chấm độc lập kịch bản C1–C6 trước Cổng duyệt chữ | QC độc lập |
| [`a2-05-media-voice`](01-san-xuat-video-a2-brand/a2-05-media-voice/SKILL.md) | Tạo voice, căn giờ từng từ (align), chọn & đo nét footage | Media / Editor |
| [`a2-06-edit-video`](01-san-xuat-video-a2-brand/a2-06-edit-video/SKILL.md) | Dựng video 9:16 từ giọng + bảng cảnh + kiểm lỗi hay trả | Editor / AI |
| [`a2-07-qc-video-vck`](01-san-xuat-video-a2-brand/a2-07-qc-video-vck/SKILL.md) | Chấm độc lập 10 điểm × 18 ô VCK trước khi gửi duyệt | QC độc lập |

### Ngăn 02 · `02-format-video-kenh-nhan/` — Cốt lõi & Khuôn format Kênh Nhạn / Xưởng
| Gáy sách | Dùng để làm gì | Ai nên dùng |
|---|---|---|
| [`nhan-core`](02-format-video-kenh-nhan/nhan-core/SKILL.md) | Chuẩn chung Kênh Nhạn (giọng, âm lượng, chữ, khung 9:16) | Mọi thành viên |
| [`nhan-content`](02-format-video-kenh-nhan/nhan-content/SKILL.md) | 7 công thức NHAN-F1..F7, phân nhánh A1–A4, chống lặp | Content / Biên kịch |
| [`nhan-a1-viral-hook`](02-format-video-kenh-nhan/nhan-a1-viral-hook/SKILL.md) | Khuôn video A1 — câu hỏi hook giữ chân người xem mới | Content / Editor |
| [`nhan-a2-kien-thuc`](02-format-video-kenh-nhan/nhan-a2-kien-thuc/SKILL.md) | Khuôn video A2 — kiến thức đồ da + 2 showcase túi VPC | Content / Editor |
| [`nhan-a3-cam-xuc`](02-format-video-kenh-nhan/nhan-a3-cam-xuc/SKILL.md) | Khuôn video A3 — kể chuyện nghề & cảm xúc | Content / Editor |
| [`nhan-a4-san-pham`](02-format-video-kenh-nhan/nhan-a4-san-pham/SKILL.md) | Khuôn video A4 — showcase sản phẩm Hàng Nhà, đẩy tồn | Content / Editor |
| [`format-phoi-do-theo-tui`](02-format-video-kenh-nhan/format-phoi-do-theo-tui/SKILL.md) | Khuôn lookbook phối đồ theo túi 4 set | Content / Editor |
| [`format-do-vui-do-da`](02-format-video-kenh-nhan/format-do-vui-do-da/SKILL.md) | Khuôn đố vui / trắc nghiệm 3 câu đồ da | Content / Editor |
| [`format-cham-diem-vong-thu`](02-format-video-kenh-nhan/format-cham-diem-vong-thu/SKILL.md) | Khuôn chấm điểm 3 vòng thử / bóc tách giá trị túi | Content / Editor |
| [`format-thu-thach-suc-chua`](02-format-video-kenh-nhan/format-thu-thach-suc-chua/SKILL.md) | Khuôn thử thách sức chứa / đếm món bỏ vừa túi-ví | Content / Editor |
| [`format-luxury-editorial`](02-format-video-kenh-nhan/format-luxury-editorial/SKILL.md) | Khuôn dựng phong cách tạp chí Luxury Editorial | Editor |
| [`ky-thuat-asmr-am-thanh`](02-format-video-kenh-nhan/ky-thuat-asmr-am-thanh/SKILL.md) | Làm lớp âm thanh ASMR thao tác đồ da | Editor / Sound |
| [`ky-thuat-motion-do-hoa`](02-format-video-kenh-nhan/ky-thuat-motion-do-hoa/SKILL.md) | Chuẩn chữ động & lớp đồ họa minh họa sạch | Editor / Motion |
| [`xuong-editor-hang-nha`](02-format-video-kenh-nhan/xuong-editor-hang-nha/SKILL.md) | Khuôn dựng Kênh Xưởng — chỉ sản phẩm Hàng Nhà VPC | Editor Kênh Xưởng |

### Ngăn 03 · `03-nghien-cuu-va-source/` — Nghiên cứu đối thủ, kế hoạch & phân tích
| Gáy sách | Dùng để làm gì | Ai nên dùng |
|---|---|---|
| [`pt-video-phan-tich-doi-thu`](03-nghien-cuu-va-source/pt-video-phan-tich-doi-thu/SKILL.md) | Mổ xẻ ngược 6 lớp video tham khảo / đối thủ (REA) | Researcher / Creator |
| [`vpc-researcher`](03-nghien-cuu-va-source/vpc-researcher/SKILL.md) | Nghiên cứu đề tài đồ da và kiểm chứng nguồn | Researcher |
| [`vpc-planner`](03-nghien-cuu-va-source/vpc-planner/SKILL.md) | Lập kế hoạch lô video theo kênh, SKU tồn và lịch đăng | Planner / Leader |
| [`vpc-analyst`](03-nghien-cuu-va-source/vpc-analyst/SKILL.md) | Đọc số liệu hiệu quả kênh và chọn format cần đẩy | Analyst / Leader |

### Ngăn 04 · `04-viet-va-dang-bai/` — Chuẩn tiếng Việt & Đăng bài
| Gáy sách | Dùng để làm gì | Ai nên dùng |
|---|---|---|
| [`humanizer-tieng-viet`](04-viet-va-dang-bai/humanizer-tieng-viet/SKILL.md) | Sửa văn AI thành tiếng Việt tự nhiên như người viết | Mọi thành viên |
| [`fb-bai-dang-anh-hang-ngay`](04-viet-va-dang-bai/fb-bai-dang-anh-hang-ngay/SKILL.md) | SOP 1 bài đăng ảnh tổng hợp túi / ngày trên Facebook | Content / Vận hành |
| [`vpc-uploader`](04-viet-va-dang-bai/vpc-uploader/SKILL.md) | Kiểm tra trước khi đăng FB/YT và đối soát đúng luật KPI | Vận hành đăng bài |

### Ngăn 05 · `05-dieu-phoi-va-ban-giao/` — Điều phối & Quy trình team
| Gáy sách | Dùng để làm gì | Ai nên dùng |
|---|---|---|
| [`handoff-ban-giao-phien`](05-dieu-phoi-va-ban-giao/handoff-ban-giao-phien/SKILL.md) | Chốt sổ & bàn giao sạch khi sang phiên chat mới hoặc đổi người | Mọi thành viên |
| [`quy-trinh-4-ben-vpc`](05-dieu-phoi-va-ban-giao/quy-trinh-4-ben-vpc/SKILL.md) | Tùy chọn nâng cao: phân vai nhiều AI & kiến trúc 3 tầng (không bắt buộc cho 1 AI) | Leader / Điều phối |

---

## Luật giữ tủ sách sạch
- **Không** đưa video/audio nặng (`.mp4`, `.mov`, `.wav`, `.zip`) lên repo — đẩy sang Google Drive.
- **Không** commit API key, page token, cookie hay mật khẩu.
- **Không** ghi đường dẫn ổ cứng, tên riêng hay mã cá nhân vào sách. Cấu hình riêng để ở `workspace.json` trên máy bạn.
- Trước khi gửi thay đổi, chạy `python -X utf8 scripts/check-portable.py`. Phải ra 0 lỗi.
- Khi thêm cuốn sách mới: đặt vào đúng ngăn, `SKILL.md` đủ 6 mục, sửa số cuốn trong `check-portable.py` và cập nhật 1 dòng vào Google Sheets **Sổ Cái VPC**.
