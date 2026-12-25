# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output


| Chức năng                 | Dữ liệu nhập (kiểu)                                                                                                                                                    | Kết quả in ra khi hợp lệ                                                                                                     | Thông báo trong các bẫy                                                                                                                                                                                                                                                                                                                                                                  |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Tạo đơn**           | - SĐT (`str`): 10 số, bắt đầu bằng `0` (bỏ khoảng trắng).<br>- Thuốc (`str`): các dòng `MÃ xSỐ`, cách nhau dấu `,` (mã 2–8 chữ/số, số lượng 1–10). | `Đã tạo đơn DTxxxx.`                                                                                                        | - SĐT sai:`Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>- **Bẫy 1 (thuốc lặp khác hoa/thường):** `Lỗi: Thuốc lặp trong đơn: <MÃ>`<br>- **Bẫy 2 (sai dạng: thiếu x, SL 0 hoặc 11, mã quá ngắn, ký tự lạ, rỗng giữa 2 dấu phẩy):** `Lỗi: Dòng thuốc sai dạng: <phần sai>`<br>- **Bẫy 3:** Đơn lỗi không được cấp mã đơn. |
| **2. Tra cứu theo khách** | - SĐT (`str`)<br>- Lựa chọn menu phụ (`str`: `"1"` hoặc `"2"`).                                                                                                       | - Chọn`1`: `Các đơn: DTxxxx, ...`<br>- Chọn `2`: `Mua nhiều nhất: <MÃ> (<TỔNG>)` (bằng nhau lấy thuốc gặp trước). | -**Bẫy 4 (khách chưa từng mua hoặc đã hủy hết đơn):** `Lỗi: Khách <số> chưa có đơn`<br>- Chọn menu phụ khác `1`/`2`: `Lựa chọn không hợp lệ.`                                                                                                                                                                                                                      |
| **3. Hủy đơn**           | - Mã đơn (`str`): dạng `DTxxxx` (bỏ khoảng trắng, không phân biệt hoa thường).                                                                                 | `Đã hủy đơn của khách <số>.`                                                                                             | -**Bẫy 4 (mã không tồn tại hoặc hủy lại đơn đã hủy):** `Lỗi: Không có đơn <MÃ>`                                                                                                                                                                                                                                                                                           |
| **4. Thoát / Nhập sai**   | - Lựa chọn menu (`str`).                                                                                                                                                 | `Đang lưu <số đơn> đơn. Tạm biệt!` và dừng.                                                                           | - Nhập ngoài`1`–`4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`                                                                                                                                                                                                                                                                                                     |

## 2. Luồng chương trình

1. Khởi tạo sổ đơn mẫu `book = make_book()` (gồm `orders`, `by_phone`, `next = 4` sau 3 đơn mẫu `DT0001`..`DT0003`).
2. Lặp vô hạn cho đến khi người dùng chọn thoát:
   - Gọi `show_menu()` in menu chính.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - **Chọn `1` (Tạo đơn):**
     - Đọc số điện thoại và chuỗi dòng thuốc.
     - Gọi `add_order(book, phone_text, items_text)` trong `try...except ValueError`.
     - Hợp lệ → in `Đã tạo đơn <MÃ>.`; lỗi → in `Lỗi: <thông báo>`.
   - **Chọn `2` (Tra cứu theo khách):**
     - Đọc số điện thoại, in menu phụ (`1. Danh sách đơn  2. Thuốc mua nhiều nhất`) và đọc `sub_choice`.
     - `sub_choice == "1"` → gọi `orders_of(book, phone_text)`, in `Các đơn: <mã 1>, <mã 2>, ...`.
     - `sub_choice == "2"` → gọi `top_medicine(book, phone_text)`, in `Mua nhiều nhất: <MÃ> (<TỔNG>)`.
     - Khác `1`/`2` → in `Lựa chọn không hợp lệ.`.
     - Nếu `orders_of` hoặc `top_medicine` báo `ValueError` → in `Lỗi: <thông báo>`.
   - **Chọn `3` (Hủy đơn):**
     - Đọc mã đơn, gọi `cancel_order(book, order_text)` trong `try...except ValueError`.
     - Hợp lệ → in `Đã hủy đơn của khách <số>.`; lỗi → in `Lỗi: <thông báo>`.
   - **Chọn `4` (Thoát):**
     - In `Đang lưu <len(book["orders"])> đơn. Tạm biệt!` và `break` để kết thúc.
   - **Lựa chọn khác:**
     - In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Hai dict sau từng thao tác

(Theo các thao tác trên màn hình mẫu; ban đầu `make_book()` đã tạo sẵn 3 đơn `DT0001`..`DT0003`)

| Thao tác | `orders` | `by_phone` |
|---|---|---|
| Khởi tạo `make_book()` (`next = 4`) | `{"DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]}, "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]}, "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]}}` | `{"0912345678": ["DT0001", "DT0003"], "0987654321": ["DT0002"]}` |
| Chọn `2`, SĐT `0912345678`, mục `1` (in `Các đơn: DT0001, DT0003`) | Không đổi | Không đổi |
| Chọn `2`, SĐT `0912345678`, mục `2` (in `Mua nhiều nhất: VITC (4)`) | Không đổi | Không đổi |
| Chọn `1`, SĐT `0987654321`, `PARA x1, VITC x2, para x3` (lỗi thuốc lặp) | Không đổi (`next` vẫn là `4`) | Không đổi |
| Chọn `1`, SĐT `0987654321`, `AMOX 2` (lỗi sai dạng) | Không đổi (`next` vẫn là `4`) | Không đổi |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

- **Vì sao tạo mã đơn sau khi kiểm tra xong dữ liệu:**
  - Trong `add_order`, cần kiểm tra hợp lệ số điện thoại và phân tích xong danh sách thuốc (`parse_items`) trước khi lấy `book["next"]` và tăng `book["next"] += 1`.
  - Nếu tăng `next` trước rồi mới kiểm tra, đơn bị lỗi sẽ làm mã đơn bị nhảy cóc (mất tính liên tục `DT0001`, `DT0002`, `DT0003`, ...).
- **Big-O tra đơn theo khách so với duyệt list toàn bộ đơn** (gọi $n$ là tổng số đơn của cả chuỗi nhà thuốc, $k$ là số đơn của một khách):
  - **Duyệt list toàn bộ đơn:** $O(n)$ cho mỗi lần tra, nên $m$ lần tra tốn $O(m \cdot n)$ — rất chậm khi $n = 30.000$.
  - **Gom theo khách bằng `dict` (`by_phone`):** tra `book["by_phone"].get(phone)` tốn trung bình $O(1)$ (và sao chép list kết quả tốn $O(k)$ với $k \ll n$), không cần duyệt toàn bộ $n$ đơn.
