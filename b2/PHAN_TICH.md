
# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem kho | Danh sách sách | In từng đầu sách, tổng số đầu sách, số cuốn và giá trị tồn | Kho rỗng: Kho sách đang trống. |
| 2. Nhập sách | Mã sách, tên, giá bán, số lượng | Nếu mã đã có thì cộng số lượng; nếu mã mới thì thêm vào cuối kho | Mã trống, mã trùng, tên trống, giá hoặc số lượng không phải số nguyên dương thì báo lỗi. |
| 3. Bán sách | Mã sách, số lượng bán | Trừ số lượng tồn và in số cuốn còn lại | Mã không có, số lượng sai hoặc bán quá tồn thì báo lỗi, kho giữ nguyên. |
| 4. Top 3 | Danh sách kho | In 3 sách có số lượng tồn lớn nhất | Kho rỗng: Kho sách đang trống. |
| Menu | Lựa chọn 1-5 | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ thì thông báo và hỏi lại. |

## 2. Luồng chương trình

1. Khởi tạo kho sách bằng make_books().
2. Hiển thị menu và nhận lựa chọn.
3. Chọn 1: Duyệt kho, tính tổng số cuốn và giá trị tồn.
4. Chọn 2: Nhập mã sách. Nếu mã đã có thì cộng số lượng tồn. Nếu mã mới thì kiểm tra thông tin và thêm sách.
5. Chọn 3: Tìm sách, kiểm tra số lượng bán và cập nhật tồn kho.
6. Chọn 4: Lấy top 3 sách tồn nhiều nhất và hiển thị.
7. Chọn 5: In thông báo đóng sổ và kết thúc.
8. Nếu nhập sai lựa chọn, hiển thị thông báo lỗi và quay lại menu.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Không nên sắp xếp trực tiếp danh sách kho vì việc sắp xếp sẽ làm thay đổi thứ tự ban đầu của các đầu sách.

Chương trình sử dụng hàm sorted() để tạo danh sách mới được sắp xếp theo số lượng tồn giảm dần.

Khi số lượng tồn bằng nhau, sorted() giữ thứ tự ban đầu nhờ tính ổn định của thuật toán sắp xếp.

Sau đó lấy 3 phần tử đầu tiên để hiển thị.

Bộ nhớ phụ:
- Danh sách phụ chứa tối đa n đầu sách.
- Độ phức tạp bộ nhớ phụ là O(n).
- Danh sách kho ban đầu không bị thay đổi.

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho | O(n) | Duyệt toàn bộ kho để hiển thị và tính tổng. |
| 2. Nhập sách | O(n) | Phải tìm mã sách để kiểm tra sách đã tồn tại hay chưa. |
| 3. Bán sách | O(n) | Phải tìm sách theo mã trước khi cập nhật số lượng. |
| 4. Top 3 | O(n log n) | Sắp xếp danh sách phụ gồm n đầu sách. |
