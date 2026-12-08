
# don_thuoc.py
"""
Nghiệp vụ danh sách đơn đặt thuốc online Pharmacity.
Mỗi đơn: [mã đơn, trạng thái, số tiền].
"""


SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    """Trả về bản sao danh sách mẫu."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Định dạng tiền: 120000 -> 120.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới vào cuối danh sách."""
    code = code.strip().upper()

    # Kiểm tra mã đơn PC và 4 chữ số.
    if len(code) != 6 or not code.startswith("PC") or not code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    # Kiểm tra số tiền.
    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    new_order = [code, "MOI", amount]
    orders.append(new_order)

    return new_order


def cancel_order(orders, code):
    """Hủy tất cả đơn đang chờ có mã tương ứng."""
    code = code.strip().upper()
    count = 0

    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1

    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")

    return count


def compact(orders):
    """
    Dồn đơn MOI lên đầu, giữ nguyên thứ tự.
    Các đơn HUY được chuyển xuống cuối.
    Sửa trực tiếp danh sách ban đầu.

    Sử dụng vùng đệm để lưu tham chiếu các đơn HUY.
    Không tạo danh sách kết quả thay thế.
    """
    write = 0
    cancelled = []
    assignments = 0

    # Một lượt duyệt danh sách gốc.
    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            if write != read:
                orders[write] = orders[read]
                assignments += 1
            write += 1
        else:
            cancelled.append(orders[read])

    # Ghi các đơn hủy về cuối danh sách.
    for order in cancelled:
        orders[write] = order
        assignments += 1
        write += 1

    return write - len(cancelled), assignments


def drop_cancelled(orders):
    """Dồn đơn MOI lên đầu rồi cắt phần đuôi một lần."""
    write = 0
    original_size = len(orders)

    # Dồn các đơn MOI về phía trước.
    for read in range(original_size):
        if orders[read][1] == "MOI":
            if write != read:
                orders[write] = orders[read]
            write += 1

    # Số đơn đã bị bỏ.
    removed = original_size - write

    # Cắt phần đuôi một lần, không xóa từng phần tử.
    del orders[write:]

    return removed


def merge_duplicates(orders):
    """Gộp các đơn trùng mã liền nhau, giữ đơn đầu tiên."""
    if not orders:
        return 0

    write = 1

    # Duyệt từ phần tử thứ hai.
    for read in range(1, len(orders)):
        if orders[read][0] != orders[write - 1][0]:
            if write != read:
                orders[write] = orders[read]
            write += 1

    removed = len(orders) - write

    # Cắt phần tử thừa một lần.
    del orders[write:]

    return removed


def reverse_in_place(orders):
    """Đảo danh sách bằng hai chỉ số từ hai đầu vào giữa."""
    left = 0
    right = len(orders) - 1

    while left < right:
        # Hoán đổi hai phần tử.
        temp = orders[left]
        orders[left] = orders[right]
        orders[right] = temp

        left += 1
        right -= 1
