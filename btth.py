"""
1. Input

- POST /products:
Nhận name và price để tạo sản phẩm mới.
- GET /products:
Không nhận dữ liệu
- DELETE /products/{product_id}:
Nhận product_id từ URL

2. Output
- Tạo thành công: trả về sản phẩm mới và HTTP 201 Created
- Lấy danh sách: trả về toàn bộ sản phẩm
- Xóa thành công: trả về thông báo xóa thành công
- Nếu name rỗng, price <= 0 hoặc không tìm thấy sản phẩm thì trả về thông báo lỗi tương ứng

3. Giải pháp
- Kiểm tra name không được rỗng
- Kiểm tra price phải lớn hơn 0
- Thêm sản phẩm mới với id tự tăng
- Trả về toàn bộ danh sách khi gọi GET
- Tìm sản phẩm theo id để xóa, nếu không tồn tại thì trả về lỗi
"""
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]


class ProductCreate(BaseModel):
    name: str
    price: float


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    if product.name.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Name cannot be empty"
        )

    if product.price <= 0:
        raise HTTPException(
            status_code=400,
            detail="Price must be greater than 0"
        )

    new_product = {
        "id": len(products) + 1,
        "name": product.name,
        "price": product.price
    }

    products.append(new_product)

    return new_product


@app.get("/products")
def get_products():
    return products


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {
                "message": "Delete product successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )