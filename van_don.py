SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    # Trường hợp cơ sở: chuỗi rỗng trả về chuỗi rỗng
    if text == "":
        return ""
    first_char = text[0]
    rest = clean(text[1:])
    if first_char == " " or first_char == "-":
        return rest
    return first_char.upper() + rest


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: hết chữ số thì tổng bằng 0
    if digits == "":
        return 0
    value = int(digits[-1])
    if double:
        value = value * 2
        if value > 9:
            value = value - 9
    # Bước đệ quy: cộng chữ số cuối với tổng phần còn lại và đảo trạng thái gấp đôi
    return value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    # Khi nối thêm chữ số kiểm tra ở cuối (không gấp đôi), chữ số cuối của body ở vị trí thứ 2 từ phải nên phải gấp đôi
    partial_sum = luhn_sum(body, True)
    return (10 - partial_sum % 10) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    cleaned = clean(text)
    digits = cleaned[2:]
    if len(cleaned) != 12 or cleaned[:2] != "JT" or not (digits.isascii() and digits.isdigit()):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: lô rỗng không có mã sai nào
    if not codes:
        return []
    first_raw = codes[0].strip()
    rest_invalid = invalid_codes(codes[1:])
    try:
        cleaned = normalize(first_raw)
        valid = is_valid(cleaned)
    except ValueError:
        valid = False
    if not valid:
        return [first_raw] + rest_invalid
    return rest_invalid


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")

    if any(parcel[0] == code for parcel in parcels):
        raise ValueError(f"Mã {code} đã được nhận")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Người nhận không được để trống")

    new_parcel = [code, clean_name]
    parcels.append(new_parcel)
    return new_parcel
