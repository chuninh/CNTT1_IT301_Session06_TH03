
1. Input / Output

| Chức năng         | Dữ liệu nhập    | Kết quả khi hợp lệ                             | Trường hợp lỗi |
|-------------------|-----------------|------------------------------------------------|----------------|
| 1. Xem đơn        | Không có        | In mã đơn, trạng thái, tiền và tổng số đơn     | Danh sách rỗng: Chưa có đơn nào. |
| 2. Nhận đơn       | Mã đơn, số tiền | Thêm đơn mới vào cuối danh sách                | Mã sai: Mã đơn phải có dạng PC và 4 chữ số |
| 2. Nhận đơn       | Số tiền         | Thêm đơn với trạng thái MOI | Tiền không phải số nguyên dương: Số tiền phải là số nguyên dương |
| 3. Hủy đơn        | Mã đơn          | Chuyển tất cả đơn MOI cùng mã sang HUY         | Không có đơn: Không có đơn <MÃ> đang chờ |
| 4.1 Bỏ đơn hủy    | Không có        | Bỏ tất cả đơn HUY                              | Không có đơn hủy: Đã bỏ 0 đơn hủy. |
| 4.2 Gộp đơn trùng | Không có        | Giữ đơn đầu tiên trong nhóm mã trùng liền nhau | Không có đơn trùng: Đã gộp 0 đơn trùng. |
| 4.3 Đảo danh sách | Không có        | Đảo thứ tự danh sách tại chỗ                   | Danh sách rỗng hoặc một đơn: Không lỗi |
| 5. Thoát          | Không có        | In thông báo và kết thúc                       | Không có |

Các kiểu dữ liệu

- `orders`: list chứa các đơn.
- Mỗi đơn là list gồm 3 phần tử:
  - Phần tử 0: mã đơn kiểu `str`.
  - Phần tử 1: trạng thái kiểu `str`.
  - Phần tử 2: số tiền kiểu `int`.
- `code`: chuỗi mã đơn.
- `amount_text`: chuỗi số tiền nhập từ bàn phím.
- `count`: số đơn được xử lý.
- `read`: chỉ số đọc.
- `write`: chỉ số ghi.

2. Luồng chương trình

2.1. Chương trình chính

1. Gọi `make_orders()` để tạo danh sách 9 đơn mẫu.
2. Hiển thị menu chính.
3. Nhận lựa chọn từ bàn phím.
4. Xử lý theo lựa chọn:
   - 1: Gọi `show_orders()`.
   - 2: Nhập mã đơn và số tiền, gọi `add_order()`.
   - 3: Nhập mã đơn, gọi `cancel_order()`.
   - 4: Gọi `clean_menu()`.
   - 5: In thông báo và kết thúc.
5. Nếu dữ liệu sai, bắt `ValueError` và in thông báo lỗi.
6. Nếu chưa chọn thoát, quay lại menu chính.

2.2. Thuật toán compact

1. Khởi tạo `write = 0`.
2. Tạo vùng đệm chứa các đơn HUY.
3. Duyệt danh sách bằng chỉ số `read`.
4. Nếu đơn có trạng thái MOI:
   - Ghi đơn vào vị trí `write` nếu hai chỉ số khác nhau.
   - Tăng `write`.
5. Nếu đơn có trạng thái HUY:
   - Lưu tham chiếu đơn vào vùng đệm.
6. Sau khi duyệt xong, ghi các đơn HUY vào phần cuối.
7. Trả về số đơn MOI và số lần gán.

2.3. Thuật toán drop_cancelled

1. Khởi tạo `write = 0`.
2. Duyệt từng đơn bằng `read`.
3. Nếu đơn là MOI:
   - Ghi vào vị trí `write` nếu cần.
   - Tăng `write`.
4. Tính số đơn bị bỏ bằng độ dài ban đầu trừ `write`.
5. Dùng `del orders[write:]` để cắt phần đuôi một lần.
6. Trả về số đơn đã bỏ.

2.4. Thuật toán merge_duplicates

1. Nếu danh sách rỗng, trả về 0.
2. Khởi tạo `write = 1`.
3. Duyệt từ phần tử thứ hai.
4. So sánh mã đơn hiện tại với mã đơn cuối cùng đã giữ.
5. Nếu khác nhau, ghi đơn hiện tại vào vị trí `write`.
6. Tăng `write`.
7. Cắt phần đuôi chứa đơn trùng.
8. Trả về số đơn đã bỏ.

2.5. Thuật toán reverse_in_place

1. Đặt `left = 0`.
2. Đặt `right = len(orders) - 1`.
3. Khi `left < right`:
   - Hoán đổi hai phần tử ở hai đầu.
   - Tăng `left`.
   - Giảm `right`.
4. Kết thúc khi hai chỉ số gặp nhau hoặc vượt qua nhau.

3. Chạy tay compact trên 9 đơn mẫu

3.1. Danh sách ban đầu

| Chỉ số | Mã đơn | Trạng thái |
| 0      | PC1001 | MOI |
| 1      | PC1002 | HUY |
| 2      | PC1003 | MOI |
| 3      | PC1003 | MOI |
| 4      | PC1004 | HUY |
| 5      | PC1005 | MOI |
| 6      | PC1005 | MOI |
| 7      | PC1005 | MOI |
| 8      | PC1006 | MOI |

3.2. Các bước thực hiện

Quy ước:
- `read`: vị trí đang đọc.
- `write`: vị trí ghi tiếp theo.
- Đơn HUY được lưu vào vùng đệm.
- Chỉ tính số lần gán khi ghi vào list orders.

| read | write trước | Thao tác                        | write sau | Số lần gán |
|-----:|------------:|---------------------------------|----------:|-----------:|
| 0    | 0           | PC1001 là MOI, giữ nguyên       | 1         | 0 |
| 1    | 1           | PC1002 là HUY, đưa vào vùng đệm | 1         | 0 |
| 2    | 1           | Ghi PC1003 vào vị trí 1         | 2         | 1 |
| 3    | 2           | Ghi PC1003 vào vị trí 2         | 3         | 2 |
| 4    | 3           | PC1004 là HUY, đưa vào vùng đệm | 3         | 2 |
| 5    | 3           | Ghi PC1005 vào vị trí 3         | 4         | 3 |
| 6    | 4           | Ghi PC1005 vào vị trí 4         | 5         | 4 |
| 7    | 5           | Ghi PC1005 vào vị trí 5         | 6         | 5 |
| 8    | 6           | Ghi PC1006 vào vị trí 6         | 7         | 6 |

Sau khi duyệt xong, ghi hai đơn HUY vào cuối:

| Vị trí ghi | Mã đơn | Số lần gán |
|-----------:|--------|-----------:|
| 7          | PC1002 | 7 |
| 8          | PC1004 | 8 |

### 3.3. Kết quả

Danh sách sau khi compact:

| Chỉ số | Mã đơn | Trạng thái |
|-------:|--------|------------|
| 0 | PC1001      | MOI        |
| 1 | PC1003      | MOI        |
| 2 | PC1003      | MOI |
| 3 | PC1005      | MOI |
| 4 | PC1005      | MOI |
| 5 | PC1005      | MOI |
| 6 | PC1006      | MOI |
| 7 | PC1002      | HUY |
| 8 | PC1004      | HUY |

- Số đơn MOI: 7.
- Số đơn HUY: 2.
- Số lần gán vào list: 8.
- Độ dài danh sách vẫn là 9.
- Thứ tự các đơn MOI được giữ nguyên.

4. So sánh remove và dồn tại chỗ

| Cách thực hiện              | Số phần tử bị dịch                                | Big-O |
|-----------------------------|---------------------------------------------------|-------|
| remove trong vòng lặp       | Có thể dịch nhiều lần, tối đa O(n²)               | O(n²) |
| Dồn tại chỗ bằng read/write | Mỗi phần tử được xét một lần, tối đa O(n) lần ghi | O(n)  |

4.1. Vì sao remove trong vòng lặp chậm?

Khi gọi `remove()` để xóa một phần tử ở giữa list, các phần tử phía sau phải dịch sang trái một vị trí.

Nếu có nhiều đơn HUY xen kẽ, việc xóa liên tục làm các phần tử bị dịch nhiều lần.

Với 200.000 đơn, số thao tác dịch có thể rất lớn, dẫn đến chương trình chạy chậm.

4.2. Vì sao dồn tại chỗ nhanh hơn?

Sử dụng hai chỉ số:

- `read`: duyệt từng phần tử.
- `write`: xác định vị trí ghi phần tử hợp lệ tiếp theo.

Mỗi phần tử chỉ được kiểm tra một lần. Không xóa từng phần tử giữa danh sách.

Do đó thời gian thực hiện là O(n).

4.3. Vì sao del orders[k:] được chấp nhận?

Sau khi dồn các phần tử cần giữ lên đầu, những phần tử cần xóa đều nằm ở cuối list.

Lệnh `del orders[k:]` chỉ cắt phần đuôi. Không cần dịch các phần tử còn lại vì không còn phần tử nào phía sau vùng bị xóa.

Vì vậy, thao tác này chỉ thực hiện một lần, không gây ra hiện tượng dịch chuyển lặp lại như remove trong vòng lặp.

5. Độ phức tạp các hàm

| Hàm              | Thời gian       | Bộ nhớ phụ |
|------------------|-----------------|------------|
| add_order        | O(1) trung bình | O(1) |
| cancel_order     | O(n)            | O(1) |
| compact          | O(n)            | O(n) |
| drop_cancelled   | O(n)            | O(1) |
| merge_duplicates | O(n)            | O(1) |
| reverse_in_place | O(n)            | O(1) |
