categories = [
    {"id": 1, "name": "推荐", "children": ["热卖爆款", "新品首发", "限时优惠", "会员精选"]},
    {"id": 2, "name": "数码", "children": ["手机配件", "蓝牙耳机", "充电设备", "智能穿戴"]},
    {"id": 3, "name": "服饰", "children": ["男装", "女装", "运动户外", "鞋靴"]},
    {"id": 4, "name": "家居", "children": ["收纳清洁", "厨房用品", "床品", "灯具"]},
    {"id": 5, "name": "食品", "children": ["休闲零食", "饮料冲调", "粮油调味", "生鲜"]},
]

products = [
    {
        "id": 1,
        "name": "无线蓝牙耳机 Pro",
        "desc": "主动降噪，长续航，通勤和运动都适合。",
        "price": 199,
        "originPrice": 299,
        "sales": 836,
        "tag": "热卖",
        "categoryId": 2,
        "cover": "/static/logo.png",
        "specs": ["白色", "黑色", "蓝色"],
    },
    {
        "id": 2,
        "name": "快充数据线套装",
        "desc": "1 米和 2 米组合装，兼顾办公桌和床头使用。",
        "price": 39,
        "originPrice": 59,
        "sales": 1280,
        "tag": "好评",
        "categoryId": 2,
        "cover": "/static/logo.png",
        "specs": ["Type-C", "Lightning"],
    },
    {
        "id": 3,
        "name": "纯棉短袖 T 恤",
        "desc": "基础版型，柔软亲肤，适合日常穿搭。",
        "price": 79,
        "originPrice": 109,
        "sales": 642,
        "tag": "新品",
        "categoryId": 3,
        "cover": "/static/logo.png",
        "specs": ["M", "L", "XL"],
    },
    {
        "id": 4,
        "name": "厨房收纳置物架",
        "desc": "多层分区，调料、餐具和小家电都能收纳。",
        "price": 129,
        "originPrice": 169,
        "sales": 417,
        "tag": "省心",
        "categoryId": 4,
        "cover": "/static/logo.png",
        "specs": ["双层", "三层"],
    },
    {
        "id": 5,
        "name": "每日坚果礼盒",
        "desc": "独立小包装，办公室和家庭都方便。",
        "price": 89,
        "originPrice": 119,
        "sales": 963,
        "tag": "精选",
        "categoryId": 5,
        "cover": "/static/logo.png",
        "specs": ["15 袋", "30 袋"],
    },
    {
        "id": 6,
        "name": "智能运动手环",
        "desc": "心率监测、睡眠记录、消息提醒一体。",
        "price": 159,
        "originPrice": 229,
        "sales": 521,
        "tag": "推荐",
        "categoryId": 2,
        "cover": "/static/logo.png",
        "specs": ["曜石黑", "松石绿"],
    },
]

cart_items = []

addresses = [
    {
        "id": 1,
        "name": "张三",
        "phone": "13800000000",
        "region": "北京市 朝阳区",
        "detail": "望京街道 88 号 1 单元 601",
        "isDefault": True,
    },
    {
        "id": 2,
        "name": "李四",
        "phone": "13900000000",
        "region": "上海市 浦东新区",
        "detail": "张江高科路 66 号",
        "isDefault": False,
    },
]

orders = [
    {
        "id": "202606270001",
        "status": "待付款",
        "productName": "无线蓝牙耳机 Pro",
        "count": 1,
        "total": 199,
    },
    {
        "id": "202606260018",
        "status": "待收货",
        "productName": "每日坚果礼盒",
        "count": 2,
        "total": 178,
    },
]

favorites = []

coupons = [
    {
        "id": 1,
        "name": "新人专享券",
        "discount": 10,
        "minAmount": 50,
        "expireDate": "2026-12-31",
        "status": "可用",
    },
    {
        "id": 2,
        "name": "满减优惠券",
        "discount": 20,
        "minAmount": 100,
        "expireDate": "2026-12-31",
        "status": "可用",
    },
]
