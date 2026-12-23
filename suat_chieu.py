
"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Kiểm tra và chuẩn hóa giờ chiếu."""
    time_text = str(text).strip()

    message = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"

    if len(time_text) != 5 or time_text[2] != ":":
        raise ValueError(message)

    if not time_text[:2].isdigit() or not time_text[3:].isdigit():
        raise ValueError(message)

    hour = int(time_text[:2])
    minute = int(time_text[3:])

    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError(message)

    return time_text


def find_show(shows, code):
    """Tìm suất theo mã, không phân biệt chữ hoa và chữ thường."""
    normalized_code = str(code).strip().upper()

    for show in shows:
        if show[0].upper() == normalized_code:
            return show

    raise ValueError(f"Không có suất {normalized_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất chiếu mới."""
    normalized_code = str(code).strip().upper()
    normalized_film = str(film).strip()

    if not normalized_code:
        raise ValueError("Mã suất trống hoặc đã có: ")

    for show in shows:
        if show[0].upper() == normalized_code:
            raise ValueError(
                f"Mã suất trống hoặc đã có: {normalized_code}"
            )

    if not normalized_film:
        raise ValueError("Tên phim không được để trống")

    normalized_time = check_time(time_text)

    try:
        seats = int(str(seats_text).strip())
    except (ValueError, TypeError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    if str(seats_text).strip() != str(seats) or not 0 <= seats <= 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([normalized_code, normalized_film, normalized_time, seats])

    return normalized_code


def sort_shows(shows, mode):
    """Trả về danh sách mới đã xếp bằng Bubble sort có cờ dừng sớm."""
    result = [show[:] for show in shows]
    passes = 0
    length = len(result)

    if length < 2:
        return result, 0

    def should_come_first(a, b):
        """Kiểm tra suất a có đứng trước suất b không."""
        if mode == "gio":
            if a[2] != b[2]:
                return a[2] < b[2]
        elif mode == "ghe":
            if a[3] != b[3]:
                return a[3] > b[3]
        else:
            raise ValueError("Chế độ xếp không hợp lệ")

        return a[0] < b[0]

    for i in range(length - 1):
        swapped = False
        passes += 1

        for j in range(length - 1 - i):
            if not should_come_first(result[j], result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        if not swapped:
            break

    return result, passes


def book(shows, code, qty_text):
    """Đặt vé và trả về số ghế còn lại."""
    show = find_show(shows, code)

    try:
        quantity = int(str(qty_text).strip())
    except (ValueError, TypeError):
        raise ValueError("Số vé phải từ 1 đến 10")

    if str(qty_text).strip() != str(quantity) or not 1 <= quantity <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    if quantity > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= quantity

    return show[3]
