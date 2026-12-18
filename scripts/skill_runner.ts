import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "320",
  "slug": "fnb-franchise-fnb-manual-pack",
  "title": "Biên soạn Bộ cẩm nang vận hành nhượng quyền thương hiệu F&B",
  "description": "Xây dựng cấu trúc và nội dung cốt lõi cho Bộ cẩm nang vận hành nhượng quyền (Franchise Operations Manual) chuẩn hóa từ nhận diện thương hiệu, setup cửa hàng, công thức pha chế/chế biến, kiểm soát chuỗi cung ứng đến quy trình kiểm tra tuân thủ (Audit) dành cho bên nhận quyền.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Mô hình kinh doanh & USP",
      "detail": "Mô tả khái niệm thương hiệu (Cafe, Trà sữa, Quán ăn nhanh, Nhà hàng), tệp khách hàng mục tiêu và lợi thế cạnh tranh cốt lõi."
    },
    {
      "field": "Yêu cầu mặt bằng & đầu tư",
      "detail": "Diện tích tối thiểu/tối ưu, mặt tiền, công suất điện nước và dự toán tổng vốn đầu tư (CapEx) của 1 cửa hàng chuẩn."
    },
    {
      "field": "Hệ thống SOP & công thức hiện có",
      "detail": "Tài liệu công thức món, quy trình phục vụ, thu ngân, vệ sinh và danh mục máy móc thiết bị đang áp dụng."
    },
    {
      "field": "Chính sách cung ứng độc quyền",
      "detail": "Danh mục nguyên liệu cốt lõi (sốt, bột, trà, cà phê, bao bì) bắt buộc nhập từ bên nhượng quyền và danh mục được phép tự mua tại địa phương."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Hoạch định cấu trúc 7 chương của Bộ Cẩm nang Vận hành Nhượng quyền",
      "actions": [
        "Thiết kế mục lục chuẩn gồm 7 phần: 1. Giới thiệu thương hiệu & Nghĩa vụ các bên -> 2. Tiêu chuẩn mặt bằng, thiết kế & Setup khai trương -> 3. Tuyển dụng & Đào tạo nhân sự -> 4. Quy trình vận hành hằng ngày (Mở/Đóng ca, Phục vụ, Thu ngân) -> 5. Công thức chuẩn & Kiểm soát chất lượng ATTP -> 6. Chuỗi cung ứng & Đặt hàng -> 7. Marketing địa phương & Kiểm tra tuân thủ (Audit).",
        "Xây dựng cơ chế bảo mật tài liệu (đóng dấu bản quyền, đánh số serial riêng cho từng đối tác nhận quyền và yêu cầu hoàn trả khi chấm dứt hợp đồng)."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa quy trình Tiền khai trương (Pre-opening Checklist) và Thiết kế",
      "actions": [
        "Lập lộ trình Gantt Chart 45-60 ngày từ lúc ký hợp đồng đến ngày khai trương (khảo sát mặt bằng, duyệt bản vẽ 3D, thi công, lắp đặt máy móc, xin giấy phép ATTP, đào tạo và chạy thử Soft Opening).",
        "Quy định bộ nhận diện thương hiệu (Brand Guidelines): bảng hiệu, đồng phục, ánh sáng, âm nhạc và cách bài trí quầy kệ."
      ]
    },
    {
      "stepTitle": "Hệ thống hóa Công thức, Thiết bị và Quy định Nguồn cung (Supply Chain)",
      "actions": [
        "Phân tách rõ 2 nhóm nguyên liệu: Nhóm cốt lõi (Core/Proprietary SKUs) bắt buộc nhập 100% từ tổng công ty để giữ đồng nhất hương vị, và Nhóm tươi sống địa phương (Local Fresh) phải đạt tiêu chuẩn kỹ thuật quy định.",
        "Đưa toàn bộ thẻ công thức chuẩn, thông số cài đặt máy móc và quy trình vệ sinh thiết bị vào chương chuyên môn."
      ]
    },
    {
      "stepTitle": "Thiết lập hệ thống Kiểm tra chất lượng (Franchise Audit & Mystery Shopper)",
      "actions": [
        "Xây dựng Bộ tiêu chuẩn chấm điểm Audit cửa hàng (100 điểm) chia theo 4 nhóm: Chất lượng sản phẩm (40%), Vệ sinh ATTP (30%), Dịch vụ khách hàng (20%), Nhận diện & POS (10%).",
        "Quy định rõ chế tài xử lý vi phạm theo cấp độ (Nhắc nhở -> Phạt vi phạm hợp đồng -> Đình chỉ cung cấp hàng/Chấm dứt quyền sử dụng thương hiệu nếu tái phạm lỗi nghiêm trọng như tự ý pha trộn nguyên liệu ngoài)."
      ]
    },
    {
      "stepTitle": "Chuẩn bị Bản giới thiệu nhượng quyền (FDD) và Quy trình cập nhật",
      "actions": [
        "Hoàn thiện Bản giới thiệu nhượng quyền thương mại đúng mẫu phụ lục Nghị định 35/2006/NĐ-CP để giao cho đối tác ít nhất 15 ngày làm việc trước khi ký hợp đồng.",
        "Thiết lập quy trình cập nhật Cẩm nang định kỳ (Manual Revision Log) khi ra mắt món mới hoặc thay đổi phần mềm POS."
      ]
    }
  ],
  "rules": [
    "Thời hạn cung cấp thông tin pháp lý bắt buộc (Nghị định 35/2006/NĐ-CP): Bên nhượng quyền phải gửi Bản giới thiệu nhượng quyền thương mại cho bên dự kiến nhận quyền chậm nhất 15 ngày làm việc trước khi ký hợp đồng.",
    "Điều kiện tiên quyết để nhượng quyền hợp pháp tại Việt Nam: Hệ thống kinh doanh dự định dùng để nhượng quyền phải đã hoạt động ít nhất 01 năm.",
    "Ngưỡng đạt chuẩn kiểm tra định kỳ (Audit Pass Score): Tối thiểu 85/100 điểm và không mắc bất kỳ lỗi 'Điểm liệt' (Zero-Tolerance) nào về ATTP hoặc bán hàng ngoài luồng."
  ],
  "pitfalls": [
    "Bán nhượng quyền khi mô hình mẫu chưa hoạt động đủ 1 năm hoặc chưa đăng ký bảo hộ nhãn hiệu độc quyền, dẫn đến rủi ro pháp lý và tranh chấp thương hiệu.",
    "Viết cẩm nang quá chung chung kiểu lý thuyết sách vở, thiếu hình ảnh minh họa thực tế, thiếu thông số định lượng cụ thể nên đối tác không thể tự làm theo.",
    "Thiếu cơ chế kiểm soát nguyên liệu đầu vào và báo cáo POS đồng bộ, khiến bên nhận quyền tự ý mua nguyên liệu rẻ bên ngoài làm hỏng uy tín chung của cả chuỗi."
  ],
  "checklist": [
    "Khung mục lục chi tiết 7 chương của Bộ Cẩm nang Vận hành Nhượng quyền (Franchise Operations Manual).",
    "Lộ trình 60 ngày triển khai mở mới cửa hàng nhượng quyền (Pre-opening Gantt Chart).",
    "Phiếu chấm điểm kiểm tra chất lượng cửa hàng nhượng quyền (Franchise Audit Scorecard 100 điểm).",
    "Checklist điều kiện pháp lý nhượng quyền tại Việt Nam (hoạt động >= 1 năm, nhãn hiệu, FDD 15 ngày)."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
