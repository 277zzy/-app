# Mall Backend

这是商城 App 的 Python 后端接口骨架，使用 Python 标准库实现，不需要安装第三方依赖。

## 目录结构

```text
mall-backend/
  app.py              # 启动入口
  config.py           # 服务配置
  data/               # 模拟数据
  routes/             # HTTP 路由处理
  services/           # 业务逻辑
  utils/              # 通用工具
```

## 启动

```bash
cd E:\uniapp\mall-backend
python app.py
```

启动后接口地址：

```text
http://127.0.0.1:8000
```

前端请求地址配置在：

```text
E:\uniapp\商城app\config\index.js
```

## 已有接口

```text
GET    /health
POST   /login
GET    /user/profile
GET    /user/stats

GET    /categories
GET    /products
GET    /products/1
GET    /search?keyword=耳机

GET    /cart
POST   /cart/add
POST   /cart/update
POST   /cart/delete

GET    /orders
GET    /orders/202606270001
POST   /orders/create
POST   /orders/pay
POST   /orders/cancel
PUT    /orders/202606270001/status

GET    /address
POST   /address
PUT    /address/1
DELETE /address/1

GET    /favorites
POST   /favorites/add
POST   /favorites/remove
GET    /coupons
POST   /contact
```

## 返回格式

接口统一返回：

```json
{
  "code": 0,
  "message": "ok",
  "data": {}
}
```
