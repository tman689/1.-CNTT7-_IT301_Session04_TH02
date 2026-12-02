"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    raw_text = input(prompt).strip()
    if not raw_text or raw_text.startswith("+") or "_" in raw_text:
        raise ValueError(message)
    try:
        value = int(raw_text)
    except ValueError:
        raise ValueError(message)
    if value < low or value > high:
        raise ValueError(message)
    return value


def _print_yearly_lines(balances, year_index):
    """In từng dòng 'Năm <i>: <tiền>' bằng đệ quy để không dùng vòng lặp."""
    if not balances:
        return
    print(f"Năm {year_index}: {money(balances[0])}")
    _print_yearly_lines(balances[1:], year_index + 1)


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                raw_principal = input("Tiền gửi (đồng): ")
                new_principal = parse_money(raw_principal)
                raw_rate = input("Lãi suất (%/năm): ")
                new_rate_bp = parse_rate(raw_rate)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                principal = new_principal
                rate_bp = new_rate_bp
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")

        elif choice == "2":
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue
            try:
                months = read_count(
                    "Số tháng: ",
                    1,
                    600,
                    "Số tháng phải là số nguyên từ 1 đến 600",
                )
                result_balance = balance_after(principal, rate_bp, months)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Sau {months} tháng: {money(result_balance)}")

        elif choice == "3":
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue
            try:
                raw_target = input("Số tiền mục tiêu (đồng): ")
                target = parse_money(raw_target)
                needed_months = months_to_reach(principal, rate_bp, target)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Cần {needed_months} tháng để đạt {money(target)}.")

        elif choice == "4":
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue
            try:
                years = read_count(
                    "Số năm: ",
                    1,
                    50,
                    "Số năm phải là số nguyên từ 1 đến 50",
                )
                table = yearly_table(principal, rate_bp, years)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                _print_yearly_lines(table, 1)

        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()