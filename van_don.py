"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express."""

SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Hoài An"],
    ["JT5120064380", "Trần Bảo Ngọc"],
    ["JT7301182643", "Lê Quốc Huy"]
]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    # Trường hợp cơ sở
    if text == "":
        return ""

    # Bỏ dấu cách và dấu gạch ngang
    if text[0] == " " or text[0] == "-":
        return clean(text[1:])

    return text[0].upper() + clean(text[1:])


def luhn_sum(digits, double):
    # Trường hợp cơ sở
    if digits == "":
        return 0

    digit = int(digits[-1])

    if double:
        digit *= 2
        if digit > 9:
            digit -= 9

    # Xét chữ số tiếp theo và đảo trạng thái gấp đôi
    return digit + luhn_sum(digits[:-1], not double)


def check_digit(body):
    return (10 - luhn_sum(body, True) % 10) % 10


def normalize(text):
    code = clean(text)

    if (
        len(code) != 12
        or not code.startswith("JT")
        or not code[2:].isascii()
        or not code[2:].isdigit()
    ):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")

    return code


def is_valid(code):
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    # Trường hợp cơ sở
    if not codes:
        return []

    original = codes[0].strip()

    try:
        code = normalize(original)
        valid = is_valid(code)
    except ValueError:
        valid = False

    if not valid:
        return [original] + invalid_codes(codes[1:])

    return invalid_codes(codes[1:])


def receive(parcels, code_text, name):
    code = normalize(code_text)

    # Kiểm tra chữ số kiểm tra
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    # Kiểm tra mã đã tồn tại
    for parcel in parcels:
        if parcel[0] == code:
            raise ValueError(f"Mã {code} đã được nhận")

    # Kiểm tra tên người nhận
    name = name.strip()

    if not name:
        raise ValueError("Người nhận không được để trống")

    # Chỉ thêm khi toàn bộ dữ liệu hợp lệ
    parcel = [code, name]
    parcels.append(parcel)

    return parcel