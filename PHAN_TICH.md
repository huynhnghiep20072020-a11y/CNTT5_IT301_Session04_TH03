# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách kiểm tra) | Chọn (`str`: `"1"` hoặc `"2"`). Cách `1`: mã vận đơn (`str`, chấp nhận chữ thường, dấu cách, gạch ngang). Cách `2`: 9 chữ số đầu (`str`) | Cách `1`: `Mã <MÃ> hợp lệ.` hoặc `Mã <MÃ> sai chữ số kiểm tra.` Cách `2`: `Mã đầy đủ: JT<9 chữ số><chữ số kiểm tra>` | Cách `1` sai dạng (thiếu/thừa số, không bắt đầu bằng `JT`, có chữ trong phần số, rỗng): `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`. Cách `2` không đúng 9 chữ số: `Lỗi: Cần đúng 9 chữ số`. Menu phụ ngoài `1..2`: `Lựa chọn không hợp lệ.` |
| 2 (Nhận đơn) | Mã vận đơn (`str`), tên người nhận (`str`) | Thêm `[mã_sạch, tên]` vào cuối danh sách và in `Đã nhận <MÃ> cho <Tên>. Có <n> đơn.` | Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`. Sai Luhn: `Lỗi: Mã vận đơn sai chữ số kiểm tra`. Mã đã nhận: `Lỗi: Mã <MÃ> đã được nhận`. Tên trống: `Lỗi: Người nhận không được để trống`. Danh sách giữ nguyên khi lỗi |
| 3 (Kiểm tra lô mã) | Chuỗi các mã cách nhau bởi dấu phẩy (`str`) | In `Hợp lệ <a>/<n> mã.` và nếu có mã sai thì in thêm `Mã sai: <mã 1>, <mã 2>, ...` (giữ nguyên thứ tự, bỏ khoảng trắng hai đầu) | Lô rỗng: in `Hợp lệ 0/0 mã.` (không in dòng `Mã sai`). Lô toàn mã hợp lệ: chỉ in `Hợp lệ <n>/<n> mã.`, không in dòng `Mã sai` |
| 4 (Xem đơn đã nhận) | Không có dữ liệu nhập | In từng đơn theo thứ tự: `<stt>. <MÃ> \| <Người nhận>` | Danh sách rỗng: không in dòng đơn nào, không báo lỗi |
| Menu chính, menu phụ | Lựa chọn menu chính (`str`: `"1"`..`"5"`), menu phụ (`str`) | Thực thi chức năng tương ứng; chọn `"5"` in `Đã đóng ca nhận hàng. Tạm biệt!` và thoát | Menu chính ngoài `"1"`..`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Menu phụ sai: `Lựa chọn không hợp lệ.` Chương trình không dừng vì lỗi |

## 2. Luồng chương trình

```text
Khởi tạo parcels = make_parcels()

Lặp vô hạn:
    Hiển thị menu chính (1..5)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()

    Nếu choice == "1":
        Hiển thị menu phụ (1: Kiểm tra một mã, 2: Tính chữ số kiểm tra)
        Đọc sub_choice
        Nếu sub_choice == "1":
            Đọc code_text -> gọi normalize(code_text) (dùng đệ quy clean)
            Nếu lỗi -> in "Lỗi: <thông báo>"
            Ngược lại -> gọi is_valid(code) (dùng đệ quy luhn_sum) -> in hợp lệ hoặc sai chữ số kiểm tra
        Ngược lại nếu sub_choice == "2":
            Đọc body; nếu không phải đúng 9 chữ số -> in "Lỗi: Cần đúng 9 chữ số"
            Ngược lại -> gọi check_digit(body) -> in "Mã đầy đủ: JT<body><digit>"
        Ngược lại:
            In "Lựa chọn không hợp lệ."

    Ngược lại nếu choice == "2":
        Đọc code_text và name
        Gọi receive(parcels, code_text, name):
            - Chuẩn hóa bằng normalize; kiểm tra Luhn bằng is_valid
            - Kiểm tra trùng mã trong parcels và tên không trống
            - Thêm [code, clean_name] vào cuối parcels
        Nếu lỗi -> in "Lỗi: <thông báo>" (danh sách giữ nguyên)
        Ngược lại -> in "Đã nhận <MÃ> cho <Tên>. Có <len(parcels)> đơn."

    Ngược lại nếu choice == "3":
        Đọc chuỗi lô mã, tách theo dấu phẩy (bỏ phần tử rỗng)
        Gọi wrong_codes = invalid_codes(codes) (đệ quy lọc mã sai giữ thứ tự)
        In "Hợp lệ <len(codes) - len(wrong_codes)>/<len(codes)> mã."
        Nếu wrong_codes không rỗng -> in "Mã sai: " + nối các mã bằng ", "

    Ngược lại nếu choice == "4":
        In toàn bộ parcels đánh số từ 1 dạng "<stt>. <MÃ> | <Người nhận>"

    Ngược lại nếu choice == "5":
        In "Đã đóng ca nhận hàng. Tạm biệt!"
        Thoát vòng lặp

    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean(text)` | `text == ""` trả về `""` | Xử lý ký tự đầu `text[0]` (bỏ nếu là `" "` hoặc `"-"`, ngược lại đổi thành chữ in hoa) rồi ghép với `clean(text[1:])` | Mỗi lần gọi cắt bỏ 1 ký tự đầu nên `len(text)` giảm đúng 1 đơn vị và chắc chắn về `0` (`""`) |
| `luhn_sum(digits, double)` | `digits == ""` trả về `0` | Lấy chữ số cuối `int(digits[-1])`, nếu `double` là `True` thì nhân 2 (lớn hơn 9 thì trừ 9), rồi cộng với `luhn_sum(digits[:-1], not double)` | Mỗi lần gọi cắt bỏ 1 chữ số cuối nên `len(digits)` giảm đúng 1 đơn vị và chắc chắn về `0` (`""`) |
| `invalid_codes(codes)` | `codes == []` trả về `[]` | Lấy `first_raw = codes[0].strip()`, kiểm tra hợp lệ bằng `normalize` + `is_valid`; nếu sai thì trả về `[first_raw] + invalid_codes(codes[1:])`, nếu đúng thì trả về `invalid_codes(codes[1:])` | Mỗi lần gọi cắt bỏ 1 phần tử đầu nên `len(codes)` giảm đúng 1 đơn vị và chắc chắn về `0` (`[]`) |

Chạy tay `luhn_sum("8402193752", False)`:

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| 1 | `2` (cuối `"8402193752"`) | Không (`False`) | `2` |
| 2 | `5` (cuối `"840219375"`) | Có (`True`) | `5 × 2 = 10 -> 10 - 9 = 1` |
| 3 | `7` (cuối `"84021937"`) | Không (`False`) | `7` |
| 4 | `3` (cuối `"8402193"`) | Có (`True`) | `3 × 2 = 6` |
| 5 | `9` (cuối `"840219"`) | Không (`False`) | `9` |
| 6 | `1` (cuối `"84021"`) | Có (`True`) | `1 × 2 = 2` |
| 7 | `2` (cuối `"8402"`) | Không (`False`) | `2` |
| 8 | `0` (cuối `"840"`) | Có (`True`) | `0 × 2 = 0` |
| 9 | `4` (cuối `"84"`) | Không (`False`) | `4` |
| 10 | `8` (cuối `"8"`) | Có (`True`) | `8 × 2 = 16 -> 16 - 9 = 7` |
| 11 | `""` (trường hợp cơ sở) | Không (`False`) | `0` |

Tổng cộng khi quay lên: `2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 + 0 = 40`. Vì `40 % 10 == 0` nên mã `JT8402193752` hợp lệ.

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

- Trong Python, chuỗi (`str`) là bất biến (`immutable`), nên mỗi lần cắt `text[1:]` đều phải cấp phát một chuỗi mới và sao chép toàn bộ các ký tự còn lại.
- Với chuỗi đầu vào dài `n` ký tự:
  - Lần gọi 1 cắt `text[1:]` chép `n - 1` ký tự.
  - Lần gọi 2 chép `n - 2` ký tự.
  - ...
  - Lần gọi `n - 1` chép `1` ký tự; lần gọi `n` chép `0` ký tự.
- **Tổng số ký tự phải chép chỉ riêng cho phép cắt `text[1:]`:**
  `(n - 1) + (n - 2) + ... + 1 + 0 = n(n - 1) / 2` ký tự.
  *(Ngoài ra, phép ghép chuỗi `first_char.upper() + rest` ở bước quay lên cũng tạo chuỗi mới ở từng tầng, tốn thêm tối đa `O(n^2)` ký tự chép.)*
- **Độ phức tạp Big-O của `clean(text)` khi cắt `text[1:]`:**
  - Thời gian: **`O(n^2)`**.
  - Bộ nhớ phụ: **`O(n^2)`** tổng dung lượng chuỗi trung gian cấp phát (độ sâu call stack là `O(n)`).
- Với mã vận đơn ngắn (`n ≈ 12..16`), `n(n - 1) / 2` chỉ khoảng ~100 ký tự nên chạy tức thì; nhưng nếu xử lý chuỗi dài hàng nghìn ký tự thì nên duyệt bằng chỉ số `index` hoặc vòng lặp gom vào list rồi `"".join(...)` để đạt `O(n)`.
