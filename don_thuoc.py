"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def _clean_phone(phone_text):
    """Chuẩn hóa và kiểm tra số điện thoại: 10 chữ số, bắt đầu bằng 0."""
    phone = "".join(phone_text.split())
    if len(phone) != 10 or not (phone.isascii() and phone.isdigit()) or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    if not text or not text.strip():
        raise ValueError(f"Dòng thuốc sai dạng: {text.strip()}")

    items = []
    seen = set()

    for raw_part in text.split(","):
        part = raw_part.strip()
        tokens = part.split()
        if len(tokens) != 2:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        code_raw, qty_raw = tokens
        code = code_raw.upper()
        # Kiểm tra mã thuốc 2-8 ký tự chữ/số ASCII và số lượng dạng x1..x10
        if not (2 <= len(code) <= 8 and code.isascii() and code.isalnum()):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        if not (qty_raw[:1] in ("x", "X") and qty_raw[1:].isascii() and qty_raw[1:].isdigit()):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        qty = int(qty_raw[1:])
        if not (1 <= qty <= 10):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen.add(code)
        items.append((code, qty))

    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    # Kiểm tra dữ liệu trước khi cấp mã đơn để đơn lỗi không làm nhảy số
    phone = _clean_phone(phone_text)
    items = parse_items(items_text)

    order_id = f"DT{book['next']:04d}"
    book["next"] += 1
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = _clean_phone(phone_text)
    order_ids = book["by_phone"].get(phone)
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_ids = orders_of(book, phone_text)
    totals = {}
    for order_id in order_ids:
        for code, qty in book["orders"][order_id]["items"]:
            totals[code] = totals.get(code, 0) + qty

    # max giữ phần tử xuất hiện đầu tiên khi bằng nhau (dict giữ thứ tự chèn)
    best_code = max(totals, key=totals.get)
    return (best_code, totals[best_code])


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = order_text.strip().upper()
    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")

    order = book["orders"].pop(order_id)
    phone = order["phone"]
    phone_orders = book["by_phone"][phone]
    phone_orders.remove(order_id)
    if not phone_orders:
        del book["by_phone"][phone]
    return phone