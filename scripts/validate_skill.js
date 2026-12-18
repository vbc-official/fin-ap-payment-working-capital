#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
