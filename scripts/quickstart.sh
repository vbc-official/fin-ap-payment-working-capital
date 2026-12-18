#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="232"
SKILL_SLUG="fin-ap-payment-working-capital"
REPO_URL="https://github.com/vbc-official/fin-ap-payment-working-capital.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Sổ chi tiết phải trả TK 331" "Danh sách nhà cung cấp, điều khoản thanh toán (Net 30/45/60), chiết khấu trả sớm, ngày đến hạn hóa đơn."
  printf '  - %s: %s\n' "Số liệu Tồn kho & Giá vốn" "Giá trị hàng tồn kho đầu kỳ - cuối kỳ và Tổng giá vốn hàng bán (COGS) trong kỳ."
  printf '  - %s: %s\n' "Số liệu Phải thu & Doanh thu" "Số dư phải thu bình quân và doanh thu bán chịu để tính đồng bộ DSO."
  printf '  - %s: %s\n' "Chi phí vốn ngắn hạn (WACC / Lãi vay)" "Lãi suất vay vốn lưu động hiện tại của doanh nghiệp để đánh giá lợi ích của chiết khấu thanh toán sớm."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng phân tích Vốn lưu động và Chu kỳ chuyển đổi tiền mặt (CCC Diagnostic Model)."
  printf '%s\n' "2. [ ] Lịch thanh toán nhà cung cấp (AP Payment Schedule) gắn với quy trình đối chiếu 3 chiều."
  printf '%s\n' "3. [ ] Bảng tính đánh giá hiệu quả Chiết khấu thanh toán sớm vs Chi phí lãi vay."
  printf '%s\n' "4. [ ] Kế hoạch hành động rút ngắn CCC và mục tiêu giải phóng tiền mặt theo quý."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
