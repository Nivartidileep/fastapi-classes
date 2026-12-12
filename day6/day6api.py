
import mysql.connector

from fastapi import FastAPI, HTTPException, status, Query, Depends
from pydantic import BaseModel, Field
from typing import Annotated, Literal
from itertools import count
from pathlib import Path
from dotenv import dotenv_values
from decimal import Decimal


env_file = Path(__file__).resolve().with_name(".env")

if not env_file.is_file():
    raise SystemExit(f".env file is not found at {env_file}")

config = dotenv_values(env_file)

required = ("DB_USER", "DB_PASSWORD", "DB_NAME")
missing = [key for key in required if not config.get(key)]

if missing:
    raise SystemExit(f"Missing or empty settings in .env: {', '.join(missing)}")


app = FastAPI(title="E-Commerce API - MySQL")


class ProductInput(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    stock: int = Field(gt=0)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)


class Product(ProductInput):
    id: int


def get_db():
    with mysql.connector.connect(
        host=config.get("DB_HOST", "localhost"),
        port=int(config.get("DB_PORT", 3306)),
        user=config["DB_USER"],
        password=config["DB_PASSWORD"],
        database=config["DB_NAME"],
    ) as connection:
        yield connection


Database = Annotated[mysql.connector.MySQLConnection, Depends(get_db)]

print(Database)
@app.get("/")
def home():
    return {"message": "Welcome to E-Commerce API - MySQL"}
@app.get("/products", response_model=list[Product])
def list_products(db: Database):
    with db.cursor(dictionary=True) as cursor:
        cursor.execute("SELECT id, name, stock, price FROM products ORDER BY id")
        return cursor.fetchall()
@app.post("/products", response_model=Product, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductInput, db: Database):
    try:
        with db.cursor() as cursor:
            cursor.execute(
                "INSERT INTO products (name, stock, price) VALUES (%s, %s, %s)",
                (product.name, product.stock, product.price),
            )
            product_id = cursor.lastrowid
            db.commit()
    except mysql.connector.Error as error:
        db.rollback()
        raise
    return Product(id=product_id, **product.model_dump())

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, port=8003)