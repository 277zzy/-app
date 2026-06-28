from data.mock_data import categories, products
from utils.response import find_by_id


def list_categories():
    return categories


def list_products(category_id="", keyword=""):
    result = products
    if category_id:
        result = [item for item in result if str(item["categoryId"]) == str(category_id)]
    if keyword:
        result = [item for item in result if keyword.lower() in item["name"].lower()]
    return result


def get_product(product_id):
    return find_by_id(products, product_id)


def search_products(keyword):
    if not keyword:
        return []
    return list_products(keyword=keyword)
