"""Xử lý dữ liệu số chuyến theo giờ bằng kỹ thuật cửa sổ trượt (Sliding Window)."""


def make_trips():
    """Trả về dữ liệu mẫu gồm 24 số: số chuyến từ giờ 0 đến giờ 23."""
    return [
        40, 25, 15, 10, 20, 60, 180, 420,
        510, 300, 220, 260, 340, 280, 210, 230,
        310, 480, 510, 420, 300, 210, 130, 70,
    ]


def check_window(trips, k):
    """Kiểm tra tính hợp lệ của kích thước cửa sổ k."""
    if not isinstance(k, int) or isinstance(k, bool):
        return False
    return 1 <= k <= len(trips)


def format_window(start_hour, k):
    """Định dạng khung k giờ bắt đầu từ start_hour theo dạng '<s>h-<s+k-1>h'."""
    end_hour = start_hour + k - 1
    return f"{start_hour}h-{end_hour}h"


def window_sums(trips, k):
    """
    Tính tổng số chuyến của từng khung k giờ liên tiếp bằng cửa sổ trượt.
    Trả về list rỗng nếu k không hợp lệ.
    """
    if not check_window(trips, k):
        return []

    n = len(trips)
    current_sum = sum(trips[:k])
    sums = [current_sum]

    for i in range(k, n):
        current_sum = current_sum + trips[i] - trips[i - k]
        sums.append(current_sum)

    return sums


def busiest(trips, k):
    """
    Tìm khung k giờ có tổng số chuyến đông nhất.
    Nếu có nhiều khung bằng nhau, chọn khung sớm nhất.
    Trả về tuple (start_hour, total_trips) hoặc None nếu k không hợp lệ.
    """
    sums = window_sums(trips, k)
    if not sums:
        return None

    best_start = 0
    best_sum = sums[0]

    for s in range(1, len(sums)):
        if sums[s] > best_sum:
            best_sum = sums[s]
            best_start = s

    return (best_start, best_sum)


def quietest(trips, k):
    """
    Tìm khung k giờ có tổng số chuyến vắng nhất.
    Nếu có nhiều khung bằng nhau, chọn khung sớm nhất.
    Trả về tuple (start_hour, total_trips) hoặc None nếu k không hợp lệ.
    """
    sums = window_sums(trips, k)
    if not sums:
        return None

    best_start = 0
    best_sum = sums[0]

    for s in range(1, len(sums)):
        if sums[s] < best_sum:
            best_sum = sums[s]
            best_start = s

    return (best_start, best_sum)


def moving_average(trips, k):
    """
    Tính trung bình trượt của từng khung k giờ liên tiếp.
    Trả về list rỗng nếu k không hợp lệ.
    """
    sums = window_sums(trips, k)
    if not sums:
        return []

    return [total / k for total in sums]
