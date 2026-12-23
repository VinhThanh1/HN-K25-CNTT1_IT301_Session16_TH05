"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    # Chuẩn hóa mã và kiểm tra đúng mẫu DMX + ba chữ số.
    product_code = str(code).strip().upper()
    if len(product_code) != 6 or not product_code.startswith("DMX") or not product_code[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    # Mã sản phẩm không phân biệt chữ hoa, chữ thường.
    for product in products:
        if product[0].upper() == product_code:
            raise ValueError("Mã đã có: " + product_code)

    product_name = str(name).strip()
    if product_name == "":
        raise ValueError("Tên sản phẩm không được để trống")

    # Chỉ chấp nhận số nguyên trong khoảng cho phép.
    try:
        price = int(str(price_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([product_code, product_name, price])
    return product_code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    # Sao chép từng dòng để không làm thay đổi danh sách gốc.
    result = [product[:] for product in products]
    comparisons = 0
    size = len(result)

    # Trả về ngay với danh sách rỗng hoặc chỉ có một sản phẩm.
    if size < 2:
        return result, 0

    # Thứ tự tăng dần theo giá; nếu bằng giá thì mã tăng dần.
    def comes_after(first, second):
        return first[2] > second[2] or (first[2] == second[2] and first[0] > second[0])

    if algorithm == "selection":
        # Mỗi vị trí tìm phần tử nhỏ nhất trong phần chưa xếp.
        for i in range(size - 1):
            min_index = i
            for j in range(i + 1, size):
                comparisons += 1
                if comes_after(result[min_index], result[j]):
                    min_index = j
            if min_index != i:
                result[i], result[min_index] = result[min_index], result[i]

    elif algorithm == "bubble":
        # Cờ swapped giúp dừng khi một lượt không cần đổi chỗ.
        for i in range(size - 1):
            swapped = False
            for j in range(size - i - 1):
                comparisons += 1
                if comes_after(result[j], result[j + 1]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True
            if not swapped:
                break

    else:
        # Chèn từng sản phẩm vào đúng vị trí trong phần bên trái đã xếp.
        for i in range(1, size):
            current = result[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if comes_after(result[j], current):
                    result[j + 1] = result[j]
                    j -= 1
                else:
                    break
            result[j + 1] = current

    return result, comparisons


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    generator = random.Random(5)
    results = []

    for size in sizes:
        # Dựng dữ liệu trước khi bấm giờ; cả ba thuật toán nhận cùng dữ liệu.
        products = []
        for index in range(size):
            code = "DMX" + str(index).zfill(3)
            name = "San pham " + str(index)
            price = generator.randint(10, 100000)
            products.append([code, name, price])

        times = []
        for algorithm in ALGORITHMS:
            elapsed = timeit.timeit(
                lambda current_algorithm=algorithm: sort_products(products, current_algorithm),
                number=1
            )
            times.append(elapsed * 1000)

        results.append((size, times[0], times[1], times[2]))

    return results
