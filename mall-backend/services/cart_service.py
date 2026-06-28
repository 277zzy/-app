from data.mock_data import cart_items
from services.catalog_service import get_product


def list_cart():
    return cart_items


def find_cart_item(product_id, spec=None):
    for item in cart_items:
        if str(item["id"]) == str(product_id) and (not spec or item.get("spec") == spec):
            return item
    return None


def add_to_cart(product_id, spec=None, count=1):
    product = get_product(product_id)
    if not product:
        return None

    selected_spec = spec or product["specs"][0]
    selected_count = int(count or 1)
    existed = find_cart_item(product["id"], selected_spec)

    if existed:
        existed["count"] += selected_count
    else:
        cart_items.append(
            {
                "id": product["id"],
                "name": product["name"],
                "price": product["price"],
                "cover": product["cover"],
                "spec": selected_spec,
                "count": selected_count,
                "checked": True,
            }
        )
    return cart_items


def update_cart_item(product_id, spec=None, count=None, checked=None):
    item = find_cart_item(product_id, spec)
    if not item:
        return None

    if count is not None:
        item["count"] = max(int(count), 1)
    if checked is not None:
        item["checked"] = bool(checked)
    return cart_items


def delete_cart_item(product_id, spec=None):
    cart_items[:] = [
        item
        for item in cart_items
        if not (str(item["id"]) == str(product_id) and (not spec or item.get("spec") == spec))
    ]
    return cart_items
