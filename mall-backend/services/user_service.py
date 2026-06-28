from data.mock_data import coupons, favorites, orders
from services.catalog_service import get_product


def login(username):
    nickname = username or "商城用户"
    return {
        "token": "mock-token",
        "userInfo": {"nickname": nickname, "avatar": "/static/logo.png"},
    }


def get_profile():
    return {"nickname": "商城用户", "avatar": "/static/logo.png"}


def get_user_stats():
    return {
        "pendingPayment": len([order for order in orders if order["status"] == "待付款"]),
        "pendingDelivery": len([order for order in orders if order["status"] == "待收货"]),
        "favorites": len(favorites),
    }


def list_favorites():
    return favorites


def add_favorite(product_id):
    product = get_product(product_id)
    if not product:
        return None

    if not any(item["id"] == product["id"] for item in favorites):
        favorites.append(
            {
                "id": product["id"],
                "name": product["name"],
                "price": product["price"],
                "cover": product["cover"],
            }
        )
    return favorites


def remove_favorite(product_id):
    favorites[:] = [item for item in favorites if str(item["id"]) != str(product_id)]
    return favorites


def list_coupons():
    return coupons


def submit_contact():
    return {
        "success": True,
        "message": "我们已收到您的反馈，客服会在 24 小时内回复。",
    }
