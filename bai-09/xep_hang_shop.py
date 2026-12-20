"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        # _ranking luôn được giữ đúng thứ tự xếp hạng.
        self._ranking = []

        # _positions ánh xạ mã shop -> chỉ số trong _ranking.
        # Nhờ đó update và rank_of tìm shop trong O(1) trung bình.
        self._positions = {}

    @staticmethod
    def _valid_rating(rating):
        # Không nhận bool dù bool là lớp con của int trong Python.
        return (
            isinstance(rating, (int, float))
            and not isinstance(rating, bool)
            and 0 <= rating <= 5
        )

    @staticmethod
    def _comes_before(shop_a, shop_b):
        """True nếu shop_a phải đứng trước shop_b."""
        code_a, rating_a = shop_a
        code_b, rating_b = shop_b

        if rating_a != rating_b:
            return rating_a > rating_b
        return code_a < code_b

    def _find_position(self, shop):
        """Tìm vị trí chèn bằng tìm kiếm nhị phân: O(log n)."""
        left = 0
        right = len(self._ranking)

        while left < right:
            middle = (left + right) // 2

            if self._comes_before(self._ranking[middle], shop):
                left = middle + 1
            else:
                right = middle
