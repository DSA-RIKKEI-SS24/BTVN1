"""Chương trình CLI Be Peak Hours - Xem khung giờ đông chuyến."""

from chuyen_theo_gio import (
    make_trips,
    check_window,
    format_window,
    busiest,
    quietest,
    moving_average,
)


def print_menu():
    """In menu chính của chương trình."""
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def read_window_size(n):
    """Đọc và kiểm tra số giờ của khung k từ người dùng."""
    raw = input("Số giờ của khung: ").strip()
    try:
        k = int(raw)
    except ValueError:
        print(f"Lỗi: Số giờ phải là số nguyên từ 1 đến {n}")
        return None

    if not (1 <= k <= n):
        print(f"Lỗi: Số giờ phải là số nguyên từ 1 đến {n}")
        return None

    return k


def main():
    """Vòng lặp điều khiển chính của ứng dụng."""
    trips = make_trips()
    n = len(trips)

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for hour, count in enumerate(trips):
                print(f"{hour}h: {count} chuyến")
            print(f"Có {n} giờ")

        elif choice == "2":
            k = read_window_size(n)
            if k is not None and check_window(trips, k):
                result = busiest(trips, k)
                if result is not None:
                    start_hour, total = result
                    window_label = format_window(start_hour, k)
                    print(f"Đông nhất: {window_label}, {total} chuyến")

        elif choice == "3":
            k = read_window_size(n)
            if k is not None and check_window(trips, k):
                result = quietest(trips, k)
                if result is not None:
                    start_hour, total = result
                    window_label = format_window(start_hour, k)
                    print(f"Vắng nhất: {window_label}, {total} chuyến")

        elif choice == "4":
            k = read_window_size(n)
            if k is not None and check_window(trips, k):
                avgs = moving_average(trips, k)
                formatted = " ".join(f"{val:.1f}" for val in avgs)
                print(f"Trung bình trượt {k} giờ ({len(avgs)} khung): {formatted}")

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()
