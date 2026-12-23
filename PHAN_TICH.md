# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem bảng giá** | Chọn `"1"` (`str`) | In danh sách theo thứ tự giá tăng dần, cùng giá theo tên: `<stt>. <tên> - <giá> đ`. Bảng gốc không đổi. | Nếu danh sách có 0 hoặc 1 phần tử: vẫn trả về list mới (bản sao) và in bình thường. |
| **2. Thêm sản phẩm** | Tên sản phẩm (`str`), Giá (`str` số nguyên) | `Đã thêm <tên đã bỏ khoảng trắng>` | - Tên rỗng/chỉ khoảng trắng: `Lỗi: Tên sản phẩm không được để trống`<br>- Tên trùng (không phân biệt hoa/thường): `Lỗi: Sản phẩm đã có: <tên>`<br>- Giá < 1000, > 5000000, thập phân, âm, chữ, rỗng: `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` |
| **3. Đổi giá** | Tên sản phẩm (`str`), Giá mới (`str` số nguyên) | `Đã đổi giá <tên>: <cũ> -> <mới>` | - Tên rỗng: `Lỗi: Tên sản phẩm không được để trống`<br>- Không tìm thấy tên: `Lỗi: Không có sản phẩm <tên>`<br>- Giá sai: `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` |
| **4. Xem k sản phẩm rẻ nhất** | `k` (`str` số nguyên từ 1 đến `n`) | In `k` dòng đầu tiên của bảng giá đã sắp xếp tăng dần. | - `k` < 1, `k` > `n`, số âm, chữ, rỗng: `Lỗi: Số sản phẩm phải từ 1 đến <n>` |
| **5. Thoát** | Chọn `"5"` (`str`) | `Đang có <n> sản phẩm. Tạm biệt!` và kết thúc chương trình. | - Nhập lựa chọn khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Bắt đầu:
  items <- make_items()
  Lặp vô hạn:
    In menu chính (1-5)
    choice <- nhập lựa chọn và bỏ khoảng trắng hai đầu
    Nếu choice == "1":
      sorted_items <- merge_sort_items(items)
      In danh sách sorted_items
    Ngược lại nếu choice == "2":
      Nhập name, price_text
      Thử gọi add_item(items, name, price_text) -> in "Đã thêm <tên>"
      Nếu ValueError -> in "Lỗi: <thông báo>"
    Ngược lại nếu choice == "3":
      Nhập name, price_text
      Thử gọi update_price(items, name, price_text) -> in "Đã đổi giá <tên>: <cũ> -> <mới>"
      Nếu ValueError -> in "Lỗi: <thông báo>"
    Ngược lại nếu choice == "4":
      Nhập k_text
      Thử gọi cheapest(items, k_text) -> in danh sách kết quả
      Nếu ValueError -> in "Lỗi: <thông báo>"
    Ngược lại nếu choice == "5":
      In "Đang có <len(items)> sản phẩm. Tạm biệt!"
      Thoát vòng lặp
    Ngược lại:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
Kết thúc
```

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

### Giải thuật từng bước (`merge_sort_items(items)`)
- **B1 (Cơ sở):** Nếu `len(items) <= 1`, trả về bản sao mới `list(items)` (đảm bảo list 1 phần tử vẫn trả về list mới, không sửa list gốc).
- **B2 (Chia):** Tính `mid = len(items) // 2`, tách thành 2 nửa `items[:mid]` và `items[mid:]`.
- **B3 (Xếp nửa trái):** Gọi đệ quy `left = merge_sort_items(items[:mid])`.
- **B4 (Xếp nửa phải):** Gọi đệ quy `right = merge_sort_items(items[mid:])`.
- **B5 (Trộn):** Dùng 2 chỉ số `i = 0`, `j = 0` duyệt `left` và `right`. So sánh `comes_first(left[i], right[j])` (giá nhỏ hơn đứng trước; cùng giá thì tên nhỏ hơn theo thứ tự từ điển đứng trước), đưa phần tử nhỏ hơn vào `merged` và tăng chỉ số tương ứng. Cuối cùng nối phần còn lại của `left` hoặc `right` vào `merged` và trả về `merged`.

### Lưu đồ

```mermaid
flowchart TD
    A["Bắt đầu merge_sort_items(items)"] --> B{"len(items) <= 1?"}
    B -- "Đúng" --> C["Trả về list(items)"]
    B -- "Sai" --> D["mid = len(items) // 2"]
    D --> E["left = merge_sort_items(items[:mid])"]
    E --> F["right = merge_sort_items(items[mid:])"]
    F --> G["Trộn left và right theo comes_first"]
    G --> H["Trả về merged"]
```

### Cây chia và các lần trộn trên 6 sản phẩm mẫu
Dữ liệu gốc:
`[("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000), ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]`

**Quá trình chia (Divide):**
- Cấp 0 (6): `[Sữa(32k), Gạo(165k), Nước mắm(39k), Dầu(52k), Mì(105k), Bánh quy(39k)]` (`mid = 3`)
  - Trái (3): `[Sữa(32k), Gạo(165k), Nước mắm(39k)]` (`mid = 1`)
    - Trái (1): `[Sữa(32k)]` -> cơ sở
    - Phải (2): `[Gạo(165k), Nước mắm(39k)]` (`mid = 1`)
      - Trái (1): `[Gạo(165k)]` -> cơ sở
      - Phải (1): `[Nước mắm(39k)]` -> cơ sở
  - Phải (3): `[Dầu(52k), Mì(105k), Bánh quy(39k)]` (`mid = 1`)
    - Trái (1): `[Dầu(52k)]` -> cơ sở
    - Phải (2): `[Mì(105k), Bánh quy(39k)]` (`mid = 1`)
      - Trái (1): `[Mì(105k)]` -> cơ sở
      - Phải (1): `[Bánh quy(39k)]` -> cơ sở

**Quá trình trộn (Merge):**
1. Trộn `[Gạo(165k)]` và `[Nước mắm(39k)]` -> `[Nước mắm(39k), Gạo(165k)]`
2. Trộn `[Sữa(32k)]` và `[Nước mắm(39k), Gạo(165k)]` -> `[Sữa(32k), Nước mắm(39k), Gạo(165k)]`
3. Trộn `[Mì(105k)]` và `[Bánh quy(39k)]` -> `[Bánh quy(39k), Mì(105k)]`
4. Trộn `[Dầu(52k)]` và `[Bánh quy(39k), Mì(105k)]` -> `[Bánh quy(39k), Dầu(52k), Mì(105k)]`
5. Trộn 2 nửa cuối cùng -> `[Sữa tươi 1L(32000), Bánh quy(39000), Nước mắm 500ml(39000), Dầu ăn 1L(52000), Mì gói thùng(105000), Gạo ST25 5kg(165000)]`
   *(Lưu ý: Bánh quy và Nước mắm 500ml cùng giá 39000, `"Bánh quy" <= "Nước mắm 500ml"` nên Bánh quy đứng trước).*

## 4. Ba câu hỏi kiểm tra đệ quy
1. **Trường hợp cơ sở (Base case) là gì và có dừng được không?**
   Có: `len(items) <= 1` trả về `list(items)` ngay lập tức, không gọi đệ quy nữa.
2. **Mỗi lần gọi đệ quy có tiến gần tới trường hợp cơ sở không?**
   Có: khi `len(items) >= 2`, `mid = len(items) // 2` luôn thỏa `1 <= mid < len(items)`, nên cả `items[:mid]` và `items[mid:]` đều có độ dài nhỏ hơn hẳn `len(items)` và tiến dần về `1`.
3. **Nếu giả sử các lời gọi đệ quy trả về kết quả đúng, bước kết hợp có cho kết quả đúng không?**
   Có: `left` và `right` đã được sắp xếp tăng dần theo `(giá, tên)`. Hàm trộn dùng `comes_first` chọn phần tử nhỏ nhất ở đầu 2 danh sách, nên danh sách `merged` thu được chắc chắn tăng dần và không sót phần tử nào.

- **Điều gì xảy ra nếu cơ sở viết `len(items) == 1`?**
  Khi truyền vào danh sách rỗng `items = []` (`len(items) == 0`), điều kiện `len(items) == 1` bị bỏ qua. Hàm sẽ tính `mid = 0 // 2 = 0`, rồi gọi đệ quy vô hạn `merge_sort_items([])` cho đến khi tràn ngăn xếp (`RecursionError`). Vì vậy bắt buộc phải dùng `len(items) <= 1`.

## 5. Big-O và so sánh với Selection sort
- **Merge sort:**
  - **Thời gian:** $O(n \log n)$ trong mọi trường hợp (tốt nhất, trung bình, xấu nhất), vì luôn chia đôi mảng $\log_2 n$ tầng và mỗi tầng trộn tốn $O(n)$.
  - **Bộ nhớ phụ:** $O(n)$ do cần tạo các danh sách mới khi cắt lát và trộn.
- **Vì sao 50.000 sản phẩm Merge sort xong nhanh còn Selection sort thì không?**
  - Với $n = 50.000$:
    - **Merge sort** cần khoảng $n \log_2 n \approx 50.000 \times 15,6 \approx 780.000$ phép so sánh, chạy trong chưa tới 1 giây (đạt yêu cầu dưới 3 giây).
    - **Selection sort** có độ phức tạp thời gian $O(n^2)$, cần khoảng $\frac{n(n-1)}{2} \approx 1,25 \times 10^9$ (1,25 tỷ) phép so sánh — gấp hơn 1.600 lần Merge sort, nên bị quá thời gian 3 giây.
