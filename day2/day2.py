# pydantic (serialization)
# defining a product model
'''from pydantic import BaseModel, Field
class Product(BaseModel):
    name: str = Field(min_length=5)
    Price: float = Field(gt=0)
    stock: int = Field(ge=0)
Product = Product(name="Laptop", Price=45000, stock=5)
print(Product)
print(Product.model_dump())
print(type(Product.model_dump()))'''

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import uvicorn

app = FastAPI()


class ProductInput(BaseModel):
    name: str = Field(min_length=5)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)


class Product(ProductInput):
    id: int


products: dict[int, Product] = {}


@app.get("/")
def home():
    return {"message": "welcome to E-Commerce API"}


@app.get("/products", response_model=list[Product])
def list_products():
    return list(products.values())


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="product not found")
    return products[product_id]


@app.post("/products", response_model=Product, status_code=201)
def create_product(data: ProductInput):
    product_id = max(products.keys(), default=0) + 1
    new_product = Product(id=product_id, **data.model_dump())
    products[product_id] = new_product
    return new_product


@app.put("/products/{product_id}", response_model=Product)
def update_product(product_id: int, data: ProductInput):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="product not found")
    updated_product = Product(id=product_id, **data.model_dump())
    products[product_id] = updated_product
    return updated_product


if __name__ == "__main__":
    uvicorn.run(app, port=8001)