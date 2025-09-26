from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, List

# 创建FastAPI应用实例
app = FastAPI(
    title="FastAPI 应用",
    description="这是一个标准的FastAPI项目模板",
    version="1.0.0"
)

# 示例数据模型
class Item(BaseModel):
    name: str
    price: float
    is_offer: Optional[bool] = None

# 根路由
@app.get("/")
async def read_root():
    return {"message": "欢迎使用FastAPI", "docs_url": "/docs", "redoc_url": "/redoc"}

# 带路径参数的路由
@app.get("/items/{item_id}")
async def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}

# 带请求体的POST路由
@app.post("/items/")
async def create_item(item: Item):
    return {"item_name": item.name, "item_price": item.price}

# 带查询参数的路由
@app.get("/items/")
async def read_items(skip: int = 0, limit: int = 10) -> List[dict]:
    return [{"item_id": i, "name": f"Item {i}"} for i in range(skip, skip + limit)]

# test new1branch

if __name__ == "__main__":
    import uvicorn
    # 运行应用，默认端口8000，开启自动重载
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
