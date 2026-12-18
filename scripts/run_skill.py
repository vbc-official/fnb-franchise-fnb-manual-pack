#!/usr/bin/env python3
"""Python runner and input validator for fnb-franchise-fnb-manual-pack."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
