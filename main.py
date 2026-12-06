from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()
    if sub_choice == "1":
        code_text = input("Mã vận đơn: ")
        try:
            code = normalize(code_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        if is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")
    elif sub_choice == "2":
        body = input("9 chữ số đầu: ").strip()
        if len(body) != 9 or not (body.isascii() and body.isdigit()):
            print("Lỗi: Cần đúng 9 chữ số")
            return
        digit = check_digit(body)
        print(f"Mã đầy đủ: JT{body}{digit}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            check_menu()
        elif choice == "2":
            code_text = input("Mã vận đơn: ")
            name = input("Người nhận: ")
            try:
                parcel = receive(parcels, code_text, name)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")
        elif choice == "3":
            batch_text = input("Nhập các mã cách nhau bởi dấu phẩy: ").strip()
            codes = [item.strip() for item in batch_text.split(",") if item.strip()] if batch_text else []
            wrong_codes = invalid_codes(codes)
            valid_count = len(codes) - len(wrong_codes)
            print(f"Hợp lệ {valid_count}/{len(codes)} mã.")
            if wrong_codes:
                print(f"Mã sai: {', '.join(wrong_codes)}")
        elif choice == "4":
            for index, parcel in enumerate(parcels, start=1):
                print(f"{index}. {parcel[0]} | {parcel[1]}")
        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
