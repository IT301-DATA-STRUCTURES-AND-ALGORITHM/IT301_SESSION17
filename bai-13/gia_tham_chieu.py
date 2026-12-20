"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Insertion sort trên bản sao: O(n^2) thời gian, O(n) bộ nhớ phụ."""
    working = prices.copy()

    # Sắp xếp tăng dần bằng Insertion sort; không làm thay đổi list gốc.
    for index in range(1, len(working)):
        current_price = working[index]
        position = index - 1

        while position >= 0 and working[position] > current_price:
            working[position + 1] = working[position]
            position -= 1

        working[position + 1] = current_price

    return working[k - 1]


def kth_cheapest_v2(prices, k):
    """Chọn lần lượt k giá nhỏ nhất: O(n*k) thời gian, O(n) bộ nhớ phụ."""
    working = prices.copy()
    size = len(working)

    # Mỗi lượt đưa giá nhỏ nhất còn lại về đúng vị trí đầu đoạn chưa xét.
    for start in range(k):
        min_index = start

        for index in range(start + 1, size):
            if working[index] < working[min_index]:
                min_index = index

        working[start], working[min_index] = working[min_index], working[start]

    return working[k - 1]


def reference_line(prices, k):
    """Kiểm tra dữ liệu rồi dùng v2; O(n*k) thời gian, O(n) bộ nhớ phụ."""
    if len(prices) == 0:
        return "Không có sản phẩm"

    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(prices):
        return f"k phải từ 1 đến {len(prices)}"

    return f"Giá thấp thứ {k}: {kth_cheapest_v2(prices, k)} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)
