"""Tính cước taxi Vinasun theo bậc quãng đường: tra bậc bằng bisect, cước lũy tiến theo từng bậc."""
from bisect import bisect_left

LIMITS = [10, 100, 300]  # ngưỡng bậc theo đơn vị 0,1 km: đến 1 km, đến 10 km, đến 30 km, trên 30 km
RATES = {"4": [12000, 15800, 13600, 11000], "7": [13000, 17600, 15000, 12400]}  # đồng/km mỗi bậc
NAMES = {"4": "xe 4 chỗ", "7": "xe 7 chỗ"}


def money(value):
    """Có sẵn. 188200 -> "188.200đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Có sẵn. 125 -> "12.5 km"."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Chuẩn hóa và kiểm tra loại xe."""
    car = text.strip()
    if car in ("4", "7"):
        return car
    raise ValueError("Loại xe phải là 4 hoặc 7")


def parse_km(text):
    """Chuyển chuỗi km sang đơn vị 0,1 km."""
    error = "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
    whole, dot, fraction = text.strip().partition(".")

    # Kiểm tra từng phần trước khi đổi sang số nguyên.
    if not whole or not whole.isascii() or not whole.isdecimal():
        raise ValueError(error)
    if dot:
        if len(fraction) != 1 or not fraction.isascii() or not fraction.isdecimal():
            raise ValueError(error)
    else:
        fraction = "0"

    digits = (whole + fraction).lstrip("0")
    if not digits or len(digits) > 4:
        raise ValueError(error)
    return int(digits)


def tier_of(tenths):
    """Trả chỉ số bậc, tính từ 0."""
    return bisect_left(LIMITS, tenths)


def fare(car, tenths):
    """Tính tiền bằng cách trừ dần quãng đường còn lại."""
    remaining = tenths
    total = 0
    previous = 0
    rates = RATES[car]

    for i, limit in enumerate(LIMITS):
        distance = min(remaining, limit - previous)
        total += distance * rates[i] // 10
        remaining -= distance
        previous = limit
        if remaining == 0:
            return total

    # Phần còn lại thuộc bậc cuối.
    return total + remaining * rates[-1] // 10


def many_trips(car, text):
    """Xử lý từng chuyến, bỏ qua phần rỗng."""
    rows = []
    for part in text.split(";"):
        if not part.strip():
            continue
        try:
            distance = parse_km(part)
        except ValueError as error:
            raise ValueError(f"Chuyến thứ {len(rows) + 1}: {error}") from None
        rows.append((distance, tier_of(distance), fare(car, distance)))

    if not rows:
        raise ValueError("Chưa nhập chuyến nào")
    return rows
