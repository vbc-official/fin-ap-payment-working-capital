---
name: fin-ap-payment-working-capital
description: >-
  Kích hoạt khi: Doanh nghiệp phải vay vốn lưu động nhiều với lãi suất cao dù hoạt động kinh doanh vẫn có lãi. Quản trị khoản phải trả nhà cung cấp (Accounts Payable), tối ưu lịch thanh toán và cân bằng 3 trụ cột DIO - DSO - DPO để rút ngắn Chu kỳ chuyển đổi tiền mặt (Cash Conversion Cycle - CCC), giải phóng dòng tiền nội tại. Đầu ra: Bảng phân tích Vốn lưu động và Chu kỳ chuyển đổi tiền mặt (CCC Diagnostic Model).
---

# Tối ưu chu kỳ phải trả (AP) và vòng quay vốn lưu động (CCC)

> **Nhóm chuyên môn:** Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn | **Repository:** `vbc-official/fin-ap-payment-working-capital`

## 1. Khi nào kích hoạt
- Doanh nghiệp phải vay vốn lưu động nhiều với lãi suất cao dù hoạt động kinh doanh vẫn có lãi.
- Phòng Tài chính thường xuyên thanh toán sớm hơn hạn hợp đồng một cách cảm tính hoặc ngược lại là trả trễ gây mất uy tín nhà cung cấp.
- Cần tái thiết kế điều khoản thanh toán với nhà cung cấp và quản trị tồn kho để giải phóng tiền mặt.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Thông tư 200/2014/TT-BTC (TK 331 Phải trả người bán, TK 152-156 Hàng tồn kho) và chuẩn mực lập Báo cáo tài chính.
- Mô hình Chu kỳ chuyển đổi tiền mặt (Cash Conversion Cycle = DIO + DSO - DPO) trong quản trị vốn lưu động.
- Nguyên tắc đối chiếu 3 chiều (3-Way Matching: PO - Biên bản nhập kho - Hóa đơn) trước khi giải ngân thanh toán.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Sổ chi tiết phải trả TK 331** | Danh sách nhà cung cấp, điều khoản thanh toán (Net 30/45/60), chiết khấu trả sớm, ngày đến hạn hóa đơn. |
| **Số liệu Tồn kho & Giá vốn** | Giá trị hàng tồn kho đầu kỳ - cuối kỳ và Tổng giá vốn hàng bán (COGS) trong kỳ. |
| **Số liệu Phải thu & Doanh thu** | Số dư phải thu bình quân và doanh thu bán chịu để tính đồng bộ DSO. |
| **Chi phí vốn ngắn hạn (WACC / Lãi vay)** | Lãi suất vay vốn lưu động hiện tại của doanh nghiệp để đánh giá lợi ích của chiết khấu thanh toán sớm. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Tính toán hiện trạng Chu kỳ chuyển đổi tiền mặt (CCC)
  - Tính đồng thời 3 chỉ số: Số ngày tồn kho bình quân (DIO), Số ngày thu tiền (DSO) và Số ngày trả tiền nhà cung cấp (DPO).
  - Tính CCC = DIO + DSO - DPO và quy đổi số ngày CCC thành số tiền vốn lưu động bị chôn (Cash Tied-up).

### Bước 2: Chuẩn hóa quy trình kiểm soát thanh toán 3 chiều (3-Way Matching)
  - Yêu cầu mọi khoản chi nhà cung cấp phải khớp 3 chứng từ: Đơn đặt hàng (PO), Biên bản giao nhận/nghiệm thu (GRN) và Hóa đơn GTGT hợp lệ.
  - Thiết lập ngày thanh toán cố định trong tuần hoặc tháng (Payment Run, ví dụ thứ 5 hằng tuần) thay vì chi lẻ tẻ mỗi ngày.

### Bước 3: Tối ưu thời điểm chi trả và đánh giá chiết khấu trả sớm
  - Chấm dứt tình trạng thanh toán trước hạn nếu không có chiết khấu; thanh toán đúng ngày đáo hạn để giữ tiền trong tài khoản tối đa.
  - Tính lãi suất quy năm (Annualized Return) của các đề nghị chiết khấu trả sớm (ví dụ 2/10 Net 30) và so sánh với lãi suất vay ngân hàng để quyết định nhận hay từ chối.

### Bước 4: Đàm phán gia hạn DPO và đồng bộ dòng tiền với nhà cung cấp
  - Phân loại nhà cung cấp theo mức độ chiến lược và tỷ trọng chi tiêu để đàm phán tăng hạn nợ (từ Net 30 lên Net 45/60) hoặc trả theo tiến độ.
  - Đề xuất các giải pháp tài trợ chuỗi cung ứng (Supply Chain Finance / Thư tín dụng L/C) nếu nhà cung cấp cần tiền sớm.

### Bước 5: Mô phỏng tác động giải phóng tiền mặt khi rút ngắn CCC
  - Tính toán lượng tiền mặt thu về khi giảm 5-10 ngày DIO, giảm 5 ngày DSO và tăng 5-10 ngày DPO.
  - Thiết lập bảng KPI theo dõi vốn lưu động hằng tháng cho Bộ phận Mua hàng (DPO, DIO), Kinh doanh (DSO) và Tài chính (CCC).

## 5. Công thức & Quy tắc kiểm soát
- DIO (Days Inventory Outstanding) = (Tồn kho bình quân / Giá vốn hàng bán) x 365.
- DPO (Days Payable Outstanding) = (Phải trả người bán bình quân / Giá vốn hàng bán hoặc Tổng mua hàng) x 365.
- CCC (Cash Conversion Cycle) = DIO + DSO - DPO (CCC càng nhỏ hoặc âm càng tốt về dòng tiền).
- Lợi suất quy năm của chiết khấu trả sớm (ví dụ d/t1 Net t2) = [d / (1 - d)] x [365 / (t2 - t1)]. Nếu lớn hơn lãi suất vay ngắn hạn thì nên trả sớm.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Kéo dài DPO một cách cực đoan bằng cách cố tình chây ì nợ quá hạn, dẫn đến bị nhà cung cấp cắt hàng, tăng giá ngầm hoặc mất chiết khấu.
- [!] Bỏ lỡ cơ hội hưởng chiết khấu 2/10 Net 30 (tương đương ~36.7%/năm) trong khi doanh nghiệp đang dư tiền gửi ngân hàng lãi suất 4-5%/năm.
- [!] Chỉ tập trung ép DPO mà quên mất DIO (tồn kho ứ đọng) mới là nguyên nhân chính chôn vốn lớn nhất.

### Checklist đầu ra bắt buộc
- [ ] Bảng phân tích Vốn lưu động và Chu kỳ chuyển đổi tiền mặt (CCC Diagnostic Model).
- [ ] Lịch thanh toán nhà cung cấp (AP Payment Schedule) gắn với quy trình đối chiếu 3 chiều.
- [ ] Bảng tính đánh giá hiệu quả Chiết khấu thanh toán sớm vs Chi phí lãi vay.
- [ ] Kế hoạch hành động rút ngắn CCC và mục tiêu giải phóng tiền mặt theo quý.
