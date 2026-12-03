# PHÂN TÍCH VÀ THIẾT KẾ: KIỂM TRA MÃ VẬN ĐƠN J&T EXPRESS

## 1. Input / Output

| Chức năng | Đầu vào | Kết quả hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Kiểm tra một mã | Chuỗi mã vận đơn | Mã JT8402193752 hợp lệ. | Sai dạng hoặc sai chữ số kiểm tra |
| Tính chữ số kiểm tra | Chuỗi 9 chữ số | Mã đầy đủ: JT2604559019 | Phải nhập đúng 9 chữ số |
| Nhận đơn | Mã vận đơn, tên người nhận | Thêm đơn vào cuối danh sách | Sai dạng, sai chữ số kiểm tra, nhận trùng hoặc tên rỗng |
| Kiểm tra lô mã | Các mã cách nhau bởi dấu phẩy | Hợp lệ a/n mã và danh sách mã sai | Lô rỗng trả Hợp lệ 0/0 mã. |
| Xem đơn đã nhận | Không có | Danh sách mã và người nhận | Không có |
| Thoát | Lựa chọn 5 | Tạm biệt! | Không có |

### Các bẫy dữ liệu

- Mã không chuẩn: jt 8402-1937-52 được chuẩn hóa thành JT8402193752.
- Mã sai dạng: Lỗi: Mã vận đơn phải gồm JT và 10 chữ số.
- Nhận đơn sai chữ số kiểm tra: Lỗi: Mã vận đơn sai chữ số kiểm tra.
- Chuỗi rỗng: clean("") trả về "".
- Lô không có mã sai: không in dòng Mã sai.
- Nhận trùng: Lỗi: Mã <MÃ> đã được nhận.
- Người nhận rỗng: Lỗi: Người nhận không được để trống.
- Menu phụ sai: Lựa chọn không hợp lệ.
- Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn bằng make_parcels().
2. Hiển thị menu chính.
3. Nhập lựa chọn từ 1 đến 5.
4. Nếu chọn 1:
   - Hiển thị menu phụ.
   - Kiểm tra mã hoặc tính chữ số kiểm tra.
5. Nếu chọn 2:
   - Nhập mã vận đơn và người nhận.
   - Chuẩn hóa mã.
   - Kiểm tra chữ số kiểm tra.
   - Kiểm tra mã trùng và tên người nhận.
   - Thêm đơn nếu hợp lệ.
6. Nếu chọn 3:
   - Tách chuỗi thành danh sách mã.
   - Gọi invalid_codes() tìm các mã sai.
   - In số mã hợp lệ và danh sách mã sai.
7. Nếu chọn 4:
   - Duyệt và in danh sách đơn đã nhận.
8. Nếu chọn 5:
   - Kết thúc chương trình.
9. Nếu có lỗi:
   - In thông báo lỗi.
   - Quay lại menu chính.

## 3. Phân tích các hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| clean(text) | text rỗng, trả "" | Xử lý ký tự đầu và gọi clean(text[1:]) | Chuỗi giảm 1 ký tự sau mỗi lần gọi |
| luhn_sum(digits, double) | digits rỗng, trả 0 | Xử lý chữ số cuối và gọi luhn_sum(digits[:-1], not double) | Chuỗi giảm 1 chữ số sau mỗi lần gọi |
| invalid_codes(codes) | List rỗng, trả [] | Kiểm tra mã đầu và gọi invalid_codes(codes[1:]) | List giảm 1 phần tử sau mỗi lần gọi |

## 4. Chạy tay thuật toán Luhn

Lời gọi: luhn_sum("8402193752", False)

Thuật toán xét chữ số từ phải sang trái.

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng | Tổng tích lũy |
|---|---|---|---|---|
| 1 | 2 | Không | 2 | 2 |
| 2 | 5 | Có | 10 - 9 = 1 | 3 |
| 3 | 7 | Không | 7 | 10 |
| 4 | 3 | Có | 6 | 16 |
| 5 | 9 | Không | 9 | 25 |
| 6 | 1 | Có | 2 | 27 |
| 7 | 2 | Không | 2 | 29 |
| 8 | 0 | Có | 0 | 29 |
| 9 | 4 | Không | 4 | 33 |
| 10 | 8 | Có | 16 - 9 = 7 | 40 |
| 11 | Chuỗi rỗng | - | 0 | 40 |

Kết quả:

luhn_sum("8402193752", False) = 40

40 % 10 = 0

Vậy mã JT8402193752 hợp lệ.

## 5. Phân tích chi phí của clean(text)

Giả sử chuỗi có n ký tự.

Mỗi lần gọi text[1:] tạo một chuỗi mới:

- Lần 1: sao chép n - 1 ký tự.
- Lần 2: sao chép n - 2 ký tự.
- ...
- Lần cuối: sao chép 0 ký tự.

Tổng số ký tự phải sao chép:

T(n) = (n - 1) + (n - 2) + ... + 1 + 0

T(n) = n(n - 1) / 2

Ví dụ n = 5:

T(5) = 4 + 3 + 2 + 1 + 0 = 10 ký tự.

Độ phức tạp thời gian: O(n²).

Độ sâu đệ quy: O(n).

Bộ nhớ phụ: O(n²) do các chuỗi cắt lát được giữ
trong những lời gọi đệ quy chưa kết thúc.

## 6. Độ phức tạp Big-O

| Hàm | Thời gian | Giải thích |
|---|---|---|
| clean | O(n²) | Cắt lát và nối chuỗi trong đệ quy |
| luhn_sum | O(n²) | Cắt lát chuỗi sau mỗi lần gọi |
| check_digit | O(1) | Xử lý đúng 9 chữ số |
| normalize | O(n²) | Gọi hàm clean để chuẩn hóa |
| is_valid | O(1) | Mã hợp lệ có đúng 10 chữ số |
| invalid_codes | O(k²) | Cắt lát và nối list, giả sử độ dài mã cố định |
| receive | O(m) | Duyệt danh sách để kiểm tra trùng, với độ dài đầu vào cố định |

Trong đó:

- n: số ký tự đầu vào.
- k: số mã trong lô.
- m: số đơn đã nhận.

## 7. Kết luận

Chương trình sử dụng đệ quy để chuẩn hóa mã, tính tổng
Luhn và kiểm tra danh sách mã sai.

Các hàm nghiệp vụ không sử dụng input() hoặc print().
Chương trình menu chịu trách nhiệm nhập và xuất dữ liệu.

Dữ liệu không hợp lệ không làm thay đổi danh sách đơn.
