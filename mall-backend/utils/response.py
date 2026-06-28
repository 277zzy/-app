def ok(data=None, message="ok"):
    return {"code": 0, "message": message, "data": data}


def fail(message="请求失败", code=1):
    return {"code": code, "message": message, "data": None}


def find_by_id(items, item_id):
    for item in items:
        if str(item.get("id")) == str(item_id):
            return item
    return None
