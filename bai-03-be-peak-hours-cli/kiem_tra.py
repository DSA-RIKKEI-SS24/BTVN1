"""Script kiểm tra tự động 4 mục cho Bài 3: Be Peak Hours CLI."""

import subprocess
import sys
import time
from chuyen_theo_gio import (
    make_trips,
    check_window,
    window_sums,
    busiest,
    quietest,
    moving_average,
)


def test_muc_1_chuc_nang_co_ban():
    trips = make_trips()
    original = trips.copy()

    assert len(trips) == 24
    assert busiest(trips, 3) == (17, 1410)
    assert quietest(trips, 3) == (2, 45)
    assert len(moving_average(trips, 3)) == 22
    assert abs(moving_average(trips, 3)[0] - (40 + 25 + 15) / 3) < 1e-9

    # Bẫy 4: Không đổi dữ liệu gốc
    assert trips == original
    print("[PASS] Mục 1: Chức năng cơ bản và bảo toàn dữ liệu gốc")


def test_muc_2_edge_cases():
    trips = make_trips()

    # Bẫy 1: Bằng nhau chọn khung sớm nhất (giờ 8 và giờ 18 đều là 510)
    assert busiest(trips, 1) == (8, 510)

    # Bẫy 2: k = 1 và k = 24
    assert len(window_sums(trips, 1)) == 24
    assert len(window_sums(trips, 24)) == 1
    assert busiest(trips, 24) == (0, sum(trips))
    assert quietest(trips, 24) == (0, sum(trips))

    # Bẫy 3: k không hợp lệ
    for invalid_k in [0, -1, 25, "abc", 2.5, True]:
        assert not check_window(trips, invalid_k)
        assert window_sums(trips, invalid_k) == []
        assert moving_average(trips, invalid_k) == []
        assert busiest(trips, invalid_k) is None
        assert quietest(trips, invalid_k) is None

    print("[PASS] Mục 2: Các trường hợp biên (Bẫy 1, 2, 3)")


def test_muc_3_hieu_nang():
    # Bẫy 5: 300.000 giờ, khung 100.000 giờ trong dưới 2 giây
    big_trips = [i % 100 for i in range(300_000)]
    start = time.perf_counter()
    res = busiest(big_trips, 100_000)
    elapsed = time.perf_counter() - start
    assert res is not None
    assert elapsed < 2.0, f"Quá chậm: {elapsed:.3f}s"
    print(f"[PASS] Mục 3: Hiệu năng dữ liệu lớn (n=300.000, k=100.000) chạy trong {elapsed:.3f}s")


def test_muc_4_cli():
    inputs = "1\n2\n3\n2\n1\n3\n6\n4\n24\n2\n0\n2\n25\n2\nabc\n9\n5\n"
    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=inputs,
        text=True,
        capture_output=True,
        timeout=5,
    )
    out = proc.stdout
    assert proc.returncode == 0
    assert "0h: 40 chuyến" in out
    assert "Có 24 giờ" in out
    assert "Đông nhất: 17h-19h, 1410 chuyến" in out
    assert "Đông nhất: 8h-8h, 510 chuyến" in out
    assert "Vắng nhất:" in out
    assert "Trung bình trượt 24 giờ (1 khung):" in out
    assert "Lỗi: Số giờ phải là số nguyên từ 1 đến 24" in out
    assert "Tạm biệt!" in out
    print("[PASS] Mục 4: Chạy tự động CLI main.py thành công")


if __name__ == "__main__":
    test_muc_1_chuc_nang_co_ban()
    test_muc_2_edge_cases()
    test_muc_3_hieu_nang()
    test_muc_4_cli()
    print("\n=> ĐẠT CẢ 4/4 MỤC KIỂM TRA!")
