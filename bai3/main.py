
# main.py
"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity."""

from don_thuoc import (
    make_orders,
    money,
    add_order,
    cancel_order,
    drop_cancelled,
    merge_duplicates,
    reverse_in_place,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Hiển thị danh sách đơn và tổng số đơn."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for index, order in enumerate(orders, start=1):
        code, status, amount = order
        print(f"{index}. {code} | {status} | {money(amount)}")

    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Menu phụ xử lý dọn danh sách."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")

    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        removed = drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")

    elif choice == "2":
        removed = merge_duplicates(orders)
        print(f"Đã gộp {removed} đơn trùng. Còn {len(orders)} đơn.")

    elif choice == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính."""
    orders = make_orders()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        # Xem danh sách.
        if choice == "1":
            show_orders(orders)

        # Nhận đơn mới.
        elif choice == "2":
            code = input("Mã đơn: ")
            amount = input("Số tiền: ")

            try:
                add_order(orders, code, amount)
                print("Đã nhận đơn thành công.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Hủy đơn.
        elif choice == "3":
            code = input("Mã đơn: ")

            try:
                count = cancel_order(orders, code)
                print(f"Đã hủy {count} đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Dọn danh sách.
        elif choice == "4":
            clean_menu(orders)

        # Thoát.
        elif choice == "5":
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break

        # Lựa chọn không hợp lệ.
        else:
            try:
                int(choice)
                print("Lựa chọn không hợp lệ.")
            except ValueError:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )


if __name__ == "__main__":
    main()
