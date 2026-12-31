# PHÂN TÍCH VÀ THIẾT KẾ - BÀI 3: HỆ THỐNG XEM KHUNG GIỜ ĐÔNG CHUYẾN (BE PEAK HOURS CLI)

## 1. Input / Output của từng chức năng và luồng chương trình

| Chức năng | Input | Output (trường hợp thường) | Output (trường hợp bẫy / lỗi) |
| :--- | :--- | :--- | :--- |
| **1. Xem số chuyến từng giờ** | Chọn `1` (dữ liệu `trips` gồm `n = 24` giờ) | In từng dòng `<giờ>h: <số> chuyến`, cuối cùng in `Có 24 giờ` | Dữ liệu gốc `trips` không bị thay đổi sau khi xem |
| **2. Khung giờ đông nhất** | Chọn `2`, nhập số nguyên `k` | `Đông nhất: <s>h-<s+k-1>h, <tổng> chuyến` | Nếu `k` không hợp lệ (`0`, `25`, chữ): in `Lỗi: Số giờ phải là số nguyên từ 1 đến 24`. Nếu nhiều khung bằng nhau (`k = 1`, giờ 8 và 18 đều `510`): chọn khung sớm nhất `8h-8h`. |
| **3. Khung giờ vắng nhất** | Chọn `3`, nhập số nguyên `k` | `Vắng nhất: <s>h-<s+k-1>h, <tổng> chuyến` | Tương tự chức năng 2: báo lỗi khi `k` sai; chọn khung sớm nhất nếu bằng nhau; `k = 24` trả về đúng 1 khung `0h-23h`. |
| **4. Trung bình trượt** | Chọn `4`, nhập số nguyên `k` | `Trung bình trượt <k> giờ (<m> khung): <v1> <v2> ...` (1 chữ số thập phân) | Nếu `k` sai: báo lỗi ở CLI, hàm nghiệp vụ trả về list rỗng `[]`. |
| **5. Thoát** | Chọn `5` | `Tạm biệt!` và kết thúc chương trình | Nhập menu ngoài `1-5`: báo lỗi và quay lại menu chính, không dừng chương trình. |

### Luồng chương trình (Mã giả)
```text
BẮT ĐẦU
  trips <- make_trips()
  n <- độ dài của trips
  LẶP vô hạn:
    In menu chính (1..5)
    Đọc choice từ người dùng
    NẾU choice == "1":
      In từng giờ và tổng số giờ
    NGƯỢC LẠI NẾU choice là "2", "3" hoặc "4":
      Đọc k; kiểm tra k là số nguyên trong đoạn [1, n]
      NẾU không hợp lệ:
        In "Lỗi: Số giờ phải là số nguyên từ 1 đến <n>"
      NGƯỢC LẠI:
        Gọi hàm nghiệp vụ tương ứng (busiest / quietest / moving_average)
        In kết quả đúng định dạng
    NGƯỢC LẠI NẾU choice == "5":
      In "Tạm biệt!"
      THOÁT vòng lặp
    NGƯỢC LẠI:
      In thông báo lỗi menu
KẾT THÚC
```

---

## 2. Các bước của `window_sums(trips, k)`, lưu đồ và bảng chạy tay

### Các bước thực hiện
- **B1:** Kiểm tra `check_window(trips, k)`. Nếu `False`, trả về list rỗng `[]`.
- **B2:** Tính tổng cửa sổ đầu tiên gồm `k` phần tử đầu: `current_sum = sum(trips[:k])`.
- **B3:** Khởi tạo danh sách kết quả `sums = [current_sum]`.
- **B4:** Lặp chỉ số `i` từ `k` đến `n - 1`:
  - Cập nhật `current_sum = current_sum + trips[i] - trips[i - k]` (thêm giờ mới vào, bỏ giờ cũ ra).
  - Thêm `current_sum` vào cuối `sums`.
- **B5:** Trả về `sums`.

### Lưu đồ (Flowchart)
```mermaid
flowchart TD
    A([Bắt đầu]) --> B{k hợp lệ?}
    B -- Sai --> C[Trả về list rỗng]
    B -- Đúng --> D[current_sum = sum of trips 0..k-1]
    D --> E[sums = current_sum, i = k]
    E --> F{i < n?}
    F -- Đúng --> G[current_sum = current_sum + trips i - trips i-k]
    G --> H[sums.append current_sum, i = i + 1]
    H --> F
    F -- Sai --> I[Trả về sums]
    C --> J([Kết thúc])
    I --> J
```

### Bảng chạy tay với `k = 3` cho 5 khung đầu
Dữ liệu đầu: `[40, 25, 15, 10, 20, 60, 180, ...]`

| Khung | Các giờ trong khung | Giờ thêm vào | Giờ bỏ ra | Tổng mới (`current_sum`) |
| :---: | :---: | :---: | :---: | :---: |
| 0 | `0h-2h` (40, 25, 15) | Khởi tạo | Không | `40 + 25 + 15 = 80` |
| 1 | `1h-3h` (25, 15, 10) | `3h` (`10`) | `0h` (`40`) | `80 + 10 - 40 = 50` |
| 2 | `2h-4h` (15, 10, 20) | `4h` (`20`) | `1h` (`25`) | `50 + 20 - 25 = 45` |
| 3 | `3h-5h` (10, 20, 60) | `5h` (`60`) | `2h` (`15`) | `45 + 60 - 15 = 90` |
| 4 | `4h-6h` (20, 60, 180) | `6h` (`180`) | `3h` (`10`) | `90 + 180 - 10 = 260` |

---

## 3. Số lượng khung khi có `n` giờ và khung `k` giờ
- Số khung hợp lệ là: **$m = n - k + 1$** (với $1 \le k \le n$).
- **Vì sao $k > n$ thì không có khung nào?** Vì khung cần $k$ giờ liên tiếp, khi $k > n$ thì toàn bộ dữ liệu không đủ số giờ để tạo thành dù chỉ một khung đầy đủ ($n - k + 1 \le 0$).

---

## 4. So sánh `>` hay `>=` trong `busiest`
- Trong hàm `busiest`, ta dùng **`>`** (lớn hơn hẳn) để giữ lại khung sớm nhất khi hai khung có tổng bằng nhau.
- **Ví dụ với `k = 1`:**
  - Khi duyệt đến giờ `8`, tổng là `510` -> cập nhật `best_sum = 510`, `best_start = 8`.
  - Khi duyệt đến giờ `18`, tổng cũng là `510`. Vì điều kiện `510 > 510` là **Sai**, chương trình không ghi đè `best_start`. Kết quả giữ nguyên là **`8h-8h`**.
  - Nếu dùng `>=`, điều kiện `510 >= 510` sẽ **Đúng** và ghi đè thành `18h-18h` (sai yêu cầu).

---

## 5. So sánh số phép toán và Big-O (`n = 300.000`, `k = 100.000`)
- **Bản cũ (cộng lại từng khung):**
  - Số khung: $m = n - k + 1 = 200.001$.
  - Mỗi khung cần khoảng $k$ phép cộng -> tổng số phép cộng xấp xỉ:
    $$200.001 	imes 100.000 pprox 2 	imes 10^{10} 	ext{ phép cộng}$$
  - Độ phức tạp thời gian: **$O(n 	imes k)$**.
- **Bản mới (cửa sổ trượt):**
  - Khởi tạo khung đầu: $k = 100.000$ phép cộng.
  - Trượt qua $200.000$ khung còn lại, mỗi bước chỉ 1 phép cộng và 1 phép trừ ($2$ phép toán/bước) -> tổng số phép toán khoảng:
    $$100.000 + 200.000 	imes 2 = 500.000 	ext{ phép toán}$$
  - Độ phức tạp thời gian: **$O(n)$**.
- **Nhận xét:** Bản mới giảm số phép toán đi khoảng 40.000 lần, dễ dàng chạy xong trong dưới 2 giây.
