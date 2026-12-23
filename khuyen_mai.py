"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    try:
        price = int(text.strip())
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    if price < 1000 or price > 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return price


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = name.strip().lower()
    for idx, (item_name, _) in enumerate(items):
        if item_name.lower() == target:
            return idx
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, clean_name) != -1:
        raise ValueError(f"Sản phẩm đã có: {clean_name}")
    price = check_price(price_text)
    items.append((clean_name, price))
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    idx = find_index(items, clean_name)
    if idx == -1:
        raise ValueError(f"Không có sản phẩm {clean_name}")
    new_price = check_price(price_text)
    old_name, old_price = items[idx]
    items[idx] = (old_name, new_price)
    return (old_name, old_price, new_price)


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    return x[1] < y[1] or (x[1] == y[1] and x[0] <= y[0])


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])

    merged = []
    i = 0
    j = 0
    len_left = len(left)
    len_right = len(right)
    while i < len_left and j < len_right:
        if comes_first(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    if i < len_left:
        merged.extend(left[i:])
    if j < len_right:
        merged.extend(right[j:])
    return merged


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    n = len(items)
    try:
        k = int(k_text.strip())
    except ValueError:
        raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")
    if k < 1 or k > n:
        raise ValueError(f"Số sản phẩm phải từ 1 đến {n}")
    return merge_sort_items(items)[:k]
