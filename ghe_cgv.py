"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    if type(rows) is not int or type(cols) is not int or not (1 <= rows <= 26) or not (1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    s = text.strip().upper()
    if len(s) < 2 or not (s[0].isascii() and s[0].isalpha()) or not (s[1:].isascii() and s[1:].isdigit()):
        raise ValueError("Ghế không hợp lệ")
    row = ord(s[0]) - ord("A")
    seat = int(s[1:]) - 1
    if row >= len(hall) or seat < 0 or seat >= len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row, seat

def seat_name(row, seat):
    return chr(65 + row) + str(seat + 1)

def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row, seat = parse_seat(hall, text)
    name = seat_name(row, seat)
    if hall[row][seat] == "X":
        raise ValueError(f"Ghế {name} đã có người đặt")
    hall[row][seat] = "X"
    return name


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row, seat = parse_seat(hall, text)
    name = seat_name(row, seat)
    if hall[row][seat] == ".":
        raise ValueError(f"Ghế {name} chưa được đặt")
    hall[row][seat] = "."
    return name


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    free = 0
    total = 0
    for row in hall:
        free += row.count(".")
        total += len(row)
    return free, total



def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    for r, row in enumerate(hall):
        run = 0                                   
        for c, cell in enumerate(row):
            if cell == ".":
                run += 1
                if run == k:
                    return seat_name(r, c - k + 1), seat_name(r, c)
            else:
                run = 0
    return None
