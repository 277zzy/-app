import time

from data.mock_data import orders
from utils.response import find_by_id


def list_orders():
    return orders


def get_order(order_id):
    return find_by_id(orders, order_id)


def create_order(items):
    if not items:
        return None

    total = sum(float(item.get("price", 0)) * int(item.get("count", 1)) for item in items)
    order = {
        "id": time.strftime("%Y%m%d%H%M%S"),
        "status": "待付款",
        "productName": items[0].get("name", "商城商品"),
        "count": sum(int(item.get("count", 1)) for item in items),
        "total": round(total, 2),
    }
    orders.insert(0, order)
    return order


def pay_order(order_id):
    order = get_order(order_id)
    if order:
        order["status"] = "待发货"
    return order


def cancel_order(order_id):
    order = get_order(order_id)
    if order:
        order["status"] = "已取消"
    return order


def update_order_status(order_id, status):
    order = get_order(order_id)
    if order and status:
        order["status"] = status
    return order
