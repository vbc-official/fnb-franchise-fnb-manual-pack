# Biên soạn Bộ cẩm nang vận hành nhượng quyền thương hiệu F&B

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Kho độc lập:** `vbc-official/fnb-franchise-fnb-manual-pack` | **Giấy phép:** MIT

Xây dựng cấu trúc và nội dung cốt lõi cho Bộ cẩm nang vận hành nhượng quyền (Franchise Operations Manual) chuẩn hóa từ nhận diện thương hiệu, setup cửa hàng, công thức pha chế/chế biến, kiểm soát chuỗi cung ứng đến quy trình kiểm tra tuân thủ (Audit) dành cho bên nhận quyền.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Biên soạn Bộ cẩm nang vận hành nhượng quyền thương hiệu F&B** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Thương hiệu F&B đã vận hành thành công mô hình mẫu (tối thiểu 2-3 cửa hàng có lãi ổn định) và chuẩn bị mở bán gói nhượng quyền thương mại.
- Đã có đối tác nhận quyền nhưng việc đào tạo và chuyển giao còn rời rạc, mỗi chi nhánh làm một kiểu làm mất bản sắc thương hiệu.
- Cần hoàn thiện tài liệu quy chuẩn vận hành để đính kèm như phụ lục bắt buộc của Hợp đồng nhượng quyền thương mại.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `fnb-franchise-fnb-manual-pack` để thực hiện: Biên soạn Bộ cẩm nang vận hành nhượng quyền thương hiệu F&B."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Biên soạn Bộ cẩm nang vận hành nhượng quyền thương hiệu F&B."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Biên soạn Bộ cẩm nang vận hành nhượng quyền thương hiệu F&B."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thương mại 2005 (Mục 8 Chương VI: Nhượng quyền thương mại) và Nghị định 35/2006/NĐ-CP (sửa đổi bởi Nghị định 08/2018/NĐ-CP).
- Nghị định 35/2006/NĐ-CP quy định nghĩa vụ cung cấp Bản giới thiệu nhượng quyền thương mại (Franchise Disclosure Document) trước khi ký hợp đồng tối thiểu 15 ngày làm việc.
- Chuẩn mực cấu trúc Bộ cẩm nang nhượng quyền quốc tế (IFA - International Franchise Association).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mô hình kinh doanh & USP** | Mô tả khái niệm thương hiệu (Cafe, Trà sữa, Quán ăn nhanh, Nhà hàng), tệp khách hàng mục tiêu và lợi thế cạnh tranh cốt lõi. |
| **Yêu cầu mặt bằng & đầu tư** | Diện tích tối thiểu/tối ưu, mặt tiền, công suất điện nước và dự toán tổng vốn đầu tư (CapEx) của 1 cửa hàng chuẩn. |
| **Hệ thống SOP & công thức hiện có** | Tài liệu công thức món, quy trình phục vụ, thu ngân, vệ sinh và danh mục máy móc thiết bị đang áp dụng. |
| **Chính sách cung ứng độc quyền** | Danh mục nguyên liệu cốt lõi (sốt, bột, trà, cà phê, bao bì) bắt buộc nhập từ bên nhượng quyền và danh mục được phép tự mua tại địa phương. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Mô hình kinh doanh & USP": "<Mô tả khái niệm thương hiệu (Cafe, Trà sữa, Quán>",
  "Yêu cầu mặt bằng & đầu tư": "<Diện tích tối thiểu/tối ưu, mặt tiền, công suất >",
  "Hệ thống SOP & công thức hiện có": "<Tài liệu công thức món, quy trình phục vụ, thu n>",
  "Chính sách cung ứng độc quyền": "<Danh mục nguyên liệu cốt lõi (sốt, bột, trà, cà >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Hoạch định cấu trúc 7 chương của Bộ Cẩm nang Vận hành Nhượng quyền
  - Thiết kế mục lục chuẩn gồm 7 phần: 1. Giới thiệu thương hiệu & Nghĩa vụ các bên -> 2. Tiêu chuẩn mặt bằng, thiết kế & Setup khai trương -> 3. Tuyển dụng & Đào tạo nhân sự -> 4. Quy trình vận hành hằng ngày (Mở/Đóng ca, Phục vụ, Thu ngân) -> 5. Công thức chuẩn & Kiểm soát chất lượng ATTP -> 6. Chuỗi cung ứng & Đặt hàng -> 7. Marketing địa phương & Kiểm tra tuân thủ (Audit).
  - Xây dựng cơ chế bảo mật tài liệu (đóng dấu bản quyền, đánh số serial riêng cho từng đối tác nhận quyền và yêu cầu hoàn trả khi chấm dứt hợp đồng).

### Bước 2: Chuẩn hóa quy trình Tiền khai trương (Pre-opening Checklist) và Thiết kế
  - Lập lộ trình Gantt Chart 45-60 ngày từ lúc ký hợp đồng đến ngày khai trương (khảo sát mặt bằng, duyệt bản vẽ 3D, thi công, lắp đặt máy móc, xin giấy phép ATTP, đào tạo và chạy thử Soft Opening).
  - Quy định bộ nhận diện thương hiệu (Brand Guidelines): bảng hiệu, đồng phục, ánh sáng, âm nhạc và cách bài trí quầy kệ.

### Bước 3: Hệ thống hóa Công thức, Thiết bị và Quy định Nguồn cung (Supply Chain)
  - Phân tách rõ 2 nhóm nguyên liệu: Nhóm cốt lõi (Core/Proprietary SKUs) bắt buộc nhập 100% từ tổng công ty để giữ đồng nhất hương vị, và Nhóm tươi sống địa phương (Local Fresh) phải đạt tiêu chuẩn kỹ thuật quy định.
  - Đưa toàn bộ thẻ công thức chuẩn, thông số cài đặt máy móc và quy trình vệ sinh thiết bị vào chương chuyên môn.

### Bước 4: Thiết lập hệ thống Kiểm tra chất lượng (Franchise Audit & Mystery Shopper)
  - Xây dựng Bộ tiêu chuẩn chấm điểm Audit cửa hàng (100 điểm) chia theo 4 nhóm: Chất lượng sản phẩm (40%), Vệ sinh ATTP (30%), Dịch vụ khách hàng (20%), Nhận diện & POS (10%).
  - Quy định rõ chế tài xử lý vi phạm theo cấp độ (Nhắc nhở -> Phạt vi phạm hợp đồng -> Đình chỉ cung cấp hàng/Chấm dứt quyền sử dụng thương hiệu nếu tái phạm lỗi nghiêm trọng như tự ý pha trộn nguyên liệu ngoài).

### Bước 5: Chuẩn bị Bản giới thiệu nhượng quyền (FDD) và Quy trình cập nhật
  - Hoàn thiện Bản giới thiệu nhượng quyền thương mại đúng mẫu phụ lục Nghị định 35/2006/NĐ-CP để giao cho đối tác ít nhất 15 ngày làm việc trước khi ký hợp đồng.
  - Thiết lập quy trình cập nhật Cẩm nang định kỳ (Manual Revision Log) khi ra mắt món mới hoặc thay đổi phần mềm POS.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thời hạn cung cấp thông tin pháp lý bắt buộc (Nghị định 35/2006/NĐ-CP): Bên nhượng quyền phải gửi Bản giới thiệu nhượng quyền thương mại cho bên dự kiến nhận quyền chậm nhất 15 ngày làm việc trước khi ký hợp đồng.
- Điều kiện tiên quyết để nhượng quyền hợp pháp tại Việt Nam: Hệ thống kinh doanh dự định dùng để nhượng quyền phải đã hoạt động ít nhất 01 năm.
- Ngưỡng đạt chuẩn kiểm tra định kỳ (Audit Pass Score): Tối thiểu 85/100 điểm và không mắc bất kỳ lỗi 'Điểm liệt' (Zero-Tolerance) nào về ATTP hoặc bán hàng ngoài luồng.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Bán nhượng quyền khi mô hình mẫu chưa hoạt động đủ 1 năm hoặc chưa đăng ký bảo hộ nhãn hiệu độc quyền, dẫn đến rủi ro pháp lý và tranh chấp thương hiệu.
- [!] Viết cẩm nang quá chung chung kiểu lý thuyết sách vở, thiếu hình ảnh minh họa thực tế, thiếu thông số định lượng cụ thể nên đối tác không thể tự làm theo.
- [!] Thiếu cơ chế kiểm soát nguyên liệu đầu vào và báo cáo POS đồng bộ, khiến bên nhận quyền tự ý mua nguyên liệu rẻ bên ngoài làm hỏng uy tín chung của cả chuỗi.

### Checklist đầu ra bắt buộc
- [ ] Khung mục lục chi tiết 7 chương của Bộ Cẩm nang Vận hành Nhượng quyền (Franchise Operations Manual).
- [ ] Lộ trình 60 ngày triển khai mở mới cửa hàng nhượng quyền (Pre-opening Gantt Chart).
- [ ] Phiếu chấm điểm kiểm tra chất lượng cửa hàng nhượng quyền (Franchise Audit Scorecard 100 điểm).
- [ ] Checklist điều kiện pháp lý nhượng quyền tại Việt Nam (hoạt động >= 1 năm, nhãn hiệu, FDD 15 ngày).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/fnb-franchise-fnb-manual-pack.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\fnb-franchise-fnb-manual-pack` (Windows) hoặc `~/.gemini/config/plugins/fnb-franchise-fnb-manual-pack` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/fnb-franchise-fnb-manual-pack/` vào `.agents/skills/fnb-franchise-fnb-manual-pack` hoặc `.claude/skills/fnb-franchise-fnb-manual-pack`.

### Cấu trúc tệp trong Repository
```text
fnb-franchise-fnb-manual-pack/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/fnb-franchise-fnb-manual-pack/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
