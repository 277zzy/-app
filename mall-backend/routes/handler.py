from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
import json

from services.address_service import add_address, delete_address, list_addresses, update_address
from services.cart_service import add_to_cart, delete_cart_item, list_cart, update_cart_item
from services.catalog_service import get_product, list_categories, list_products, search_products
from services.order_service import (
    cancel_order,
    create_order,
    get_order,
    list_orders,
    pay_order,
    update_order_status,
)
from services.user_service import (
    add_favorite,
    get_profile,
    get_user_stats,
    list_coupons,
    list_favorites,
    login,
    remove_favorite,
    submit_contact,
)
from utils.response import fail, ok


class MallHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_json(ok())

    def do_GET(self):
        path, query = self.parse_url()

        if path == "/health":
            return self.send_json(ok({"status": "running"}))
        if path == "/categories":
            return self.send_json(ok(list_categories()))
        if path == "/products":
            return self.send_json(ok(list_products(query_value(query, "categoryId"), query_value(query, "keyword"))))
        if path.startswith("/products/"):
            product = get_product(path.rsplit("/", 1)[-1])
            if not product:
                return self.send_json(fail("商品不存在"), status=404)
            return self.send_json(ok(product))
        if path == "/cart":
            return self.send_json(ok(list_cart()))
        if path == "/orders":
            return self.send_json(ok(list_orders()))
        if path.startswith("/orders/"):
            order = get_order(path.rsplit("/", 1)[-1])
            if not order:
                return self.send_json(fail("订单不存在"), status=404)
            return self.send_json(ok(order))
        if path == "/address":
            return self.send_json(ok(list_addresses()))
        if path == "/user/profile":
            return self.send_json(ok(get_profile()))
        if path == "/user/stats":
            return self.send_json(ok(get_user_stats()))
        if path == "/favorites":
            return self.send_json(ok(list_favorites()))
        if path == "/coupons":
            return self.send_json(ok(list_coupons()))
        if path == "/search":
            return self.send_json(ok(search_products(query_value(query, "keyword"))))

        self.send_json(fail("接口不存在"), status=404)

    def do_POST(self):
        path, _query = self.parse_url()
        body = self.read_body()

        if path == "/login":
            return self.send_json(ok(login(body.get("username"))))
        if path == "/cart/add":
            result = add_to_cart(body.get("id") or body.get("productId"), body.get("spec"), body.get("count") or 1)
            if result is None:
                return self.send_json(fail("商品不存在"), status=404)
            return self.send_json(ok(result))
        if path == "/cart/update":
            result = update_cart_item(body.get("id"), body.get("spec"), body.get("count"), body.get("checked"))
            if result is None:
                return self.send_json(fail("购物车商品不存在"), status=404)
            return self.send_json(ok(result))
        if path == "/cart/delete":
            return self.send_json(ok(delete_cart_item(body.get("id"), body.get("spec"))))
        if path == "/orders/create":
            order = create_order(body.get("items") or [])
            if not order:
                return self.send_json(fail("请选择商品"))
            return self.send_json(ok(order))
        if path == "/address":
            return self.send_json(ok(add_address(body)))
        if path == "/favorites/add":
            result = add_favorite(body.get("productId"))
            if result is None:
                return self.send_json(fail("商品不存在"), status=404)
            return self.send_json(ok(result))
        if path == "/favorites/remove":
            return self.send_json(ok(remove_favorite(body.get("productId"))))
        if path == "/orders/pay":
            order = pay_order(body.get("orderId"))
            if not order:
                return self.send_json(fail("订单不存在"), status=404)
            return self.send_json(ok(order))
        if path == "/orders/cancel":
            order = cancel_order(body.get("orderId"))
            if not order:
                return self.send_json(fail("订单不存在"), status=404)
            return self.send_json(ok(order))
        if path == "/contact":
            return self.send_json(ok(submit_contact()))

        self.send_json(fail("接口不存在"), status=404)

    def do_PUT(self):
        path, _query = self.parse_url()
        body = self.read_body()

        if path.startswith("/address/"):
            address = update_address(path.rsplit("/", 1)[-1], body)
            if not address:
                return self.send_json(fail("地址不存在"), status=404)
            return self.send_json(ok(address))
        if path.startswith("/orders/"):
            parts = path.split("/")
            if len(parts) == 4 and parts[3] == "status":
                order = update_order_status(parts[2], body.get("status"))
                if not order:
                    return self.send_json(fail("订单不存在"), status=404)
                return self.send_json(ok(order))

        self.send_json(fail("接口不存在"), status=404)

    def do_DELETE(self):
        path, _query = self.parse_url()

        if path.startswith("/address/"):
            return self.send_json(ok(delete_address(path.rsplit("/", 1)[-1])))

        self.send_json(fail("接口不存在"), status=404)

    def parse_url(self):
        parsed = urlparse(self.path)
        return parsed.path, parse_qs(parsed.query)

    def read_body(self):
        length = int(self.headers.get("Content-Length") or 0)
        if not length:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        if not raw:
            return {}
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {}

    def send_json(self, payload, status=200):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format, *args):
        return


def query_value(query, key, default=""):
    return query.get(key, [default])[0]
