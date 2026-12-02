# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| Chức năng 1: Nhập tiền gửi và lãi suất | Tiền gửi (`str`, nguyên `1.000.000`–`10.000.000.000`), lãi suất (`str`, `0`–`20` %/năm, tối đa 2 số lẻ) | `Đã lưu: gửi <tiền>, lãi <x.xx>%/năm.` | Tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`<br>Lãi sai: `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân` |
| Chức năng 2: Số dư sau n tháng | Số tháng (`str`, nguyên `1`–`600`) | `Sau <n> tháng: <tiền>` | Chưa nhập gói (1): `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Số tháng sai: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| Chức năng 3: Số tháng để đạt mục tiêu | Số tiền mục tiêu (`str`, qua `parse_money`) | `Cần <k> tháng để đạt <tiền>.` (bằng `0` nếu đã đạt) | Chưa nhập gói (1): `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Tiền mục tiêu sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`<br>Lãi tháng = `0`: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`<br>Quá `600` tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu` |
| Chức năng 4: Bảng số dư cuối mỗi năm | Số năm (`str`, nguyên `1`–`50`) | Từng dòng `Năm <i>: <tiền>` (`i` từ `1` đến `years`) | Chưa nhập gói (1): `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Số năm sai: `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| Chức năng 5: Thoát | Chọn `5` trên menu | `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` và thoát | Nhập menu khác `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

## 2. Luồng chương trình

1. Khởi tạo `principal = None`, `rate_bp = None`.
2. Lặp vô hạn hiển thị menu `1`–`5` và đọc lựa chọn từ người dùng:
   - **Chọn `1`**: gọi `parse_money` và `parse_rate`. Nếu hợp lệ thì cập nhật `principal`, `rate_bp` và in `Đã lưu: gửi <tiền>, lãi <x.xx>%/năm.`; nếu lỗi `ValueError` thì in `Lỗi: <thông báo>`.
   - **Chọn `2`**: nếu chưa có `principal` hoặc `rate_bp` thì in `Chưa nhập tiền gửi và lãi suất (chức năng 1).`. Ngược lại đọc số tháng `1–600` bằng `read_count`, gọi `balance_after(principal, rate_bp, months)` và in kết quả.
   - **Chọn `3`**: nếu chưa có `principal` hoặc `rate_bp` thì in `Chưa nhập tiền gửi và lãi suất (chức năng 1).`. Ngược lại đọc mục tiêu bằng `parse_money`, gọi `months_to_reach(principal, rate_bp, target)` (bắt `ValueError` nếu lãi 1 tháng bằng `0` hoặc vượt `600` tháng) và in `Cần <k> tháng để đạt <tiền>.`.
   - **Chọn `4`**: nếu chưa có `principal` hoặc `rate_bp` thì in `Chưa nhập tiền gửi và lãi suất (chức năng 1).`. Ngược lại đọc số năm `1–50` bằng `read_count`, gọi `yearly_table(principal, rate_bp, years)` và in từng năm.
   - **Chọn `5`**: in `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` và kết thúc vòng lặp.
   - **Khác `1–5`**: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại đầu vòng lặp.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
| :--- | :--- | :--- | :--- |
| `balance_after` | `months == 0`: trả về `principal`. | Tính `interest = principal * rate_bp // 120000`, gọi `balance_after(principal + interest, rate_bp, months - 1)`. | Tham số `months` giảm `1` sau mỗi lời gọi (từ giá trị không âm) nên chắc chắn chạm `0` sau `months` bước. |
| `months_to_reach` | `principal >= target`: trả về `months`. Điều kiện dừng lỗi: `interest == 0` raise `ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")`; `months >= MAX_MONTHS` raise `ValueError("Cần hơn 600 tháng để đạt mục tiêu")`. | Cộng lãi `principal + interest` và tăng `months + 1`, gọi đệ quy `months_to_reach`. | Khi `interest == 0` lập tức báo lỗi ngay; khi lãi dương và tăng dần (hoặc giữ nguyên tối thiểu `>= 1` đồng/tháng) thì số dư tăng ít nhất `1` đồng mỗi tháng nên hoặc đạt `target` hoặc chạm mốc `600` tháng và dừng. |
| `yearly_table` | `years == 0`: trả về `[]`. | Tính số dư cuối năm 1 bằng `balance_after(principal, rate_bp, 12)` và ghép `[end_of_year_1] + yearly_table(end_of_year_1, rate_bp, years - 1)`. | Tham số `years` giảm `1` sau mỗi lời gọi nên luôn về `0` sau `years` bước. |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

* **Số tầng gọi tối đa của `months_to_reach`:** Khi cần tối đa `600` tháng (tương đương 50 năm), hàm thực hiện `1` lời gọi ban đầu (`months = 0`) cộng tối đa `600` lời gọi đệ quy (`months = 1` đến `600`), tức **tối đa `601` tầng gọi** (và `602` nếu tính cả lần kiểm tra vượt `600` tháng trước khi dừng).
* **Vì sao giới hạn `600` tháng giúp tránh `RecursionError`:** Giới hạn đệ quy mặc định của CPython thường là `1000` khung ngăn xếp (call stack). Việc chặn ở `MAX_MONTHS = 600` giữ độ sâu đệ quy nằm gọn dưới ngưỡng `1000` (khoảng `~600` tầng), đồng thời ngăn các trường hợp mục tiêu quá lớn hoặc tăng trưởng rất chậm kéo dài hàng nghìn tháng gây tràn call stack hoặc treo chương trình.