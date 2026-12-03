"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express."""

from van_don import (
    make_parcels,
    normalize,
    is_valid,
    check_digit,
    invalid_codes,
    receive
)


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
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()

    if choice == "1":
        text = input("Mã vận đơn: ")
        code = normalize(text)

        if is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")

    elif choice == "2":
        body = input("9 chữ số đầu: ").strip()

        if (
            len(body) != 9
            or not body.isascii()
            or not body.isdigit()
        ):
            raise ValueError("Phải nhập đúng 9 chữ số")

        digit = check_digit(body)
        print(f"Mã đầy đủ: JT{body}{digit}")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    parcels = make_parcels()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                check_menu()

            elif choice == "2":
                code = input("Mã vận đơn: ")
                name = input("Người nhận: ")

                parcel = receive(parcels, code, name)

                print(f"Đã nhận đơn {parcel[0]}.")

            elif choice == "3":
                text = input("Nhập các mã cách nhau bởi dấu phẩy: ")

                if not text.strip():
                    codes = []
                else:
                    codes = text.split(",")

                wrong_codes = invalid_codes(codes)

                valid_count = len(codes) - len(wrong_codes)

                print(f"Hợp lệ {valid_count}/{len(codes)} mã.")

                if wrong_codes:
                    print("Mã sai: " + ", ".join(wrong_codes))

            elif choice == "4":
                for i, parcel in enumerate(parcels, start=1):
                    print(f"{i}. {parcel[0]} | {parcel[1]}")

            elif choice == "5":
                print("Tạm biệt!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()