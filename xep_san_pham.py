
"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; kiểm tra mã, tên và giá; trả về mã sản phẩm."""
    normalized_code = str(code).strip().upper()
    normalized_name = str(name).strip()

    # Kiểm tra định dạng mã DMX và ba chữ số.
    if (len(normalized_code) != 6
            or not normalized_code.startswith("DMX")
            or not normalized_code[3:].isdigit()):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    # Kiểm tra mã trùng.
    for product in products:
        if product[0] == normalized_code:
            raise ValueError(f"Mã đã có: {normalized_code}")

    if not normalized_name:
        raise ValueError("Tên sản phẩm không được để trống")

    # Kiểm tra giá phải là số nguyên.
    price_value = str(price_text).strip()

    if not price_value.isdigit():
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    price = int(price_value)

    if not 10 <= price <= 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([normalized_code, normalized_name, price])

    return normalized_code


def sort_products(products, algorithm):
    """Trả về danh sách mới đã xếp và số phép so sánh hai sản phẩm."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    # Sao chép dữ liệu để không thay đổi danh sách ban đầu.
    result = [product[:] for product in products]
    comparisons = 0
    length = len(result)

    # So sánh theo giá, nếu bằng giá thì theo mã.
    def comes_before(a, b):
        return (a[2], a[0]) < (b[2], b[0])

    # Selection sort.
    if algorithm == "selection":
        for i in range(length - 1):
            min_index = i

            for j in range(i + 1, length):
                comparisons += 1

                if comes_before(result[j], result[min_index]):
                    min_index = j

            if min_index != i:
                result[i], result[min_index] = result[min_index], result[i]

    # Bubble sort có cờ dừng sớm.
    elif algorithm == "bubble":
        for i in range(length - 1):
            swapped = False

            for j in range(length - 1 - i):
                comparisons += 1

                if not comes_before(result[j], result[j + 1]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True

            if not swapped:
                break

    # Insertion sort.
    elif algorithm == "insertion":
        for i in range(1, length):
            current = result[i]
            j = i - 1

            while j >= 0:
                comparisons += 1

                if comes_before(current, result[j]):
                    result[j + 1] = result[j]
                    j -= 1
                else:
                    break

            result[j + 1] = current

    return result, comparisons


def bench(sizes):
    """Đo thời gian ba thuật toán bằng timeit; dữ liệu được tạo trước khi đo."""
    rng = random.Random(5)
    results = []

    for n in sizes:
        # Tạo dữ liệu ngẫu nhiên bên ngoài phần tính giờ.
        products = [
            [f"DMX{i:03d}", f"Sản phẩm {i}", rng.randint(10, 100000)]
            for i in range(n)
        ]

        row = [n]

        for algorithm in ALGORITHMS:
            # Mỗi thuật toán nhận cùng dữ liệu và tự xếp bản sao.
            elapsed = timeit.timeit(
                lambda: sort_products(products, algorithm),
                number=1
            )

            row.append(elapsed * 1000)

        results.append(tuple(row))

    return results
