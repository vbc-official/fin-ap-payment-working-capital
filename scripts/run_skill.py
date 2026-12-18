#!/usr/bin/env python3
"""Python runner and input validator for fin-ap-payment-working-capital."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "232",
  "slug": "fin-ap-payment-working-capital",
  "title": "Tối ưu chu kỳ phải trả (AP) và vòng quay vốn lưu động (CCC)",
  "description": "Quản trị khoản phải trả nhà cung cấp (Accounts Payable), tối ưu lịch thanh toán và cân bằng 3 trụ cột DIO - DSO - DPO để rút ngắn Chu kỳ chuyển đổi tiền mặt (Cash Conversion Cycle - CCC), giải phóng dòng tiền nội tại.",
  "category": "Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Sổ chi tiết phải trả TK 331",
      "detail": "Danh sách nhà cung cấp, điều khoản thanh toán (Net 30/45/60), chiết khấu trả sớm, ngày đến hạn hóa đơn."
    },
    {
      "field": "Số liệu Tồn kho & Giá vốn",
      "detail": "Giá trị hàng tồn kho đầu kỳ - cuối kỳ và Tổng giá vốn hàng bán (COGS) trong kỳ."
    },
    {
      "field": "Số liệu Phải thu & Doanh thu",
      "detail": "Số dư phải thu bình quân và doanh thu bán chịu để tính đồng bộ DSO."
    },
    {
      "field": "Chi phí vốn ngắn hạn (WACC / Lãi vay)",
      "detail": "Lãi suất vay vốn lưu động hiện tại của doanh nghiệp để đánh giá lợi ích của chiết khấu thanh toán sớm."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Tính toán hiện trạng Chu kỳ chuyển đổi tiền mặt (CCC)",
      "actions": [
        "Tính đồng thời 3 chỉ số: Số ngày tồn kho bình quân (DIO), Số ngày thu tiền (DSO) và Số ngày trả tiền nhà cung cấp (DPO).",
        "Tính CCC = DIO + DSO - DPO và quy đổi số ngày CCC thành số tiền vốn lưu động bị chôn (Cash Tied-up)."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa quy trình kiểm soát thanh toán 3 chiều (3-Way Matching)",
      "actions": [
        "Yêu cầu mọi khoản chi nhà cung cấp phải khớp 3 chứng từ: Đơn đặt hàng (PO), Biên bản giao nhận/nghiệm thu (GRN) và Hóa đơn GTGT hợp lệ.",
        "Thiết lập ngày thanh toán cố định trong tuần hoặc tháng (Payment Run, ví dụ thứ 5 hằng tuần) thay vì chi lẻ tẻ mỗi ngày."
      ]
    },
    {
      "stepTitle": "Tối ưu thời điểm chi trả và đánh giá chiết khấu trả sớm",
      "actions": [
        "Chấm dứt tình trạng thanh toán trước hạn nếu không có chiết khấu; thanh toán đúng ngày đáo hạn để giữ tiền trong tài khoản tối đa.",
        "Tính lãi suất quy năm (Annualized Return) của các đề nghị chiết khấu trả sớm (ví dụ 2/10 Net 30) và so sánh với lãi suất vay ngân hàng để quyết định nhận hay từ chối."
      ]
    },
    {
      "stepTitle": "Đàm phán gia hạn DPO và đồng bộ dòng tiền với nhà cung cấp",
      "actions": [
        "Phân loại nhà cung cấp theo mức độ chiến lược và tỷ trọng chi tiêu để đàm phán tăng hạn nợ (từ Net 30 lên Net 45/60) hoặc trả theo tiến độ.",
        "Đề xuất các giải pháp tài trợ chuỗi cung ứng (Supply Chain Finance / Thư tín dụng L/C) nếu nhà cung cấp cần tiền sớm."
      ]
    },
    {
      "stepTitle": "Mô phỏng tác động giải phóng tiền mặt khi rút ngắn CCC",
      "actions": [
        "Tính toán lượng tiền mặt thu về khi giảm 5-10 ngày DIO, giảm 5 ngày DSO và tăng 5-10 ngày DPO.",
        "Thiết lập bảng KPI theo dõi vốn lưu động hằng tháng cho Bộ phận Mua hàng (DPO, DIO), Kinh doanh (DSO) và Tài chính (CCC)."
      ]
    }
  ],
  "rules": [
    "DIO (Days Inventory Outstanding) = (Tồn kho bình quân / Giá vốn hàng bán) x 365.",
    "DPO (Days Payable Outstanding) = (Phải trả người bán bình quân / Giá vốn hàng bán hoặc Tổng mua hàng) x 365.",
    "CCC (Cash Conversion Cycle) = DIO + DSO - DPO (CCC càng nhỏ hoặc âm càng tốt về dòng tiền).",
    "Lợi suất quy năm của chiết khấu trả sớm (ví dụ d/t1 Net t2) = [d / (1 - d)] x [365 / (t2 - t1)]. Nếu lớn hơn lãi suất vay ngắn hạn thì nên trả sớm."
  ],
  "pitfalls": [
    "Kéo dài DPO một cách cực đoan bằng cách cố tình chây ì nợ quá hạn, dẫn đến bị nhà cung cấp cắt hàng, tăng giá ngầm hoặc mất chiết khấu.",
    "Bỏ lỡ cơ hội hưởng chiết khấu 2/10 Net 30 (tương đương ~36.7%/năm) trong khi doanh nghiệp đang dư tiền gửi ngân hàng lãi suất 4-5%/năm.",
    "Chỉ tập trung ép DPO mà quên mất DIO (tồn kho ứ đọng) mới là nguyên nhân chính chôn vốn lớn nhất."
  ],
  "checklist": [
    "Bảng phân tích Vốn lưu động và Chu kỳ chuyển đổi tiền mặt (CCC Diagnostic Model).",
    "Lịch thanh toán nhà cung cấp (AP Payment Schedule) gắn với quy trình đối chiếu 3 chiều.",
    "Bảng tính đánh giá hiệu quả Chiết khấu thanh toán sớm vs Chi phí lãi vay.",
    "Kế hoạch hành động rút ngắn CCC và mục tiêu giải phóng tiền mặt theo quý."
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
