#Product Categories and Category Filtering with FasAPI + MySQL
import mysql.connector
from dotenv import load_dotenv
import uvicorn
from fastapi import FastAPI,HTTPException,Depends,Query,Response
from mysql.connector import Error,MySQLConnection
from pydantic import BaseModel,ConfigDict,Field,model_validator
from decimal import Decimal
from pathlib import Path
from typing import Annotated,Literal
import os
env_path = Path(__file__).resolve().parent / ".env"

load_dotenv(env_path, override=True)

app = FastAPI(title = "Ecommerce Product with Categories API - MYSQL")
#pydantic models
print(Path(__file__).resolve().parent / ".env",'hello')

print("HOST:", os.getenv("DB_HOST"))
print("PORT:", os.getenv("DB_PORT"))
print("USER:", os.getenv("DB_USER"))
print("NAME:", os.getenv("DB_NAME"))


env_path = Path(__file__).resolve().parent / ".env"

print("ENV PATH:", env_path)
print("FILE EXISTS:", env_path.is_file())

load_dotenv(env_path, override=True)

print("HOST:", os.getenv("DB_HOST"))
print("PORT:", os.getenv("DB_PORT"))
print("USER:", os.getenv("DB_USER"))
print("NAME:", os.getenv("DB_NAME"))
ProductName = Annotated[str,Field(min_length=2,max_length=50)]
Price = Annotated[Decimal,Field(gt=0,max_digits=10,
                                decimal_places=2)]

Stock = Annotated[int,Field(ge=0)]
class ProductInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    name:ProductName
    price:Price
    stock:Stock
class Product(ProductInput):
    id : int
class ProductPatch(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name:ProductName | None = None
    price :Price | None = None
    stock : Stock | None = None
    #this will enforce patch body to have min 1 field
    @model_validator(mode="after")
    def validate_changes(self):
        changes = self.model_dump(exclude_unset=True)
        if not changes:
            raise ValueError("Provide at least one field to update")
        if any(value is None for value in changes.values()):
            raise ValueError("Updated fields cannot be null")
        return self
class Category(BaseModel):
    id:int
    name:str
class CatalogProduct(Product):
    category_id : int | None
    Category_name: str | None
# def get_db():
#     try:
#         connection = mysql.connector.connect(
#             host=os.getenv("DB_HOST"),
#             port=int(os.getenv("DB_PORT", "3306")),
#             user=os.getenv("DB_USER"),
#             password=os.getenv("DB_PASSWORD"),
#             database=os.getenv("DB_NAME")
#         )
        
#     except (Error, Exception) as exec:
#         raise HTTPException(status_code=500, detail=f"Database connection error: {exec}")
#     try:
#         yield connection
#     finally:
#         connection.close()


def get_db():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        yield connection

    except Error as exec:
        raise HTTPException(
            status_code=500,
            detail=f"Database connection error: {exec}"
        )

    finally:
        if 'connection' in locals() and connection.is_connected():
            connection.close()

Database = Annotated[MySQLConnection,Depends(get_db)]
print(Database)
CATALOG_SELECT = """
SELECT p.id, p.name, p.price, p.stock, c.id AS category_id, c.name AS category_name
FROM products p 
LEFT JOIN categories c ON p.category_id = c.id""".strip()
SORT_OPTIONS = {
    "id_asc": "p.id ASC",
    "price_asc": "p.price ASC,p.id ASC",
    "price_desc": "p.price DESC,p.id ASC"
}
SortOrder = Literal["id_asc","price_asc","price_desc"]
#find products
def find_products(cursor,product_id:int):
    """Find product"""
    cursor.execute(f"{CATALOG_SELECT} WHERE p.id = %s",(product_id,))
    product = cursor.fetchone()
    if product is None:
        raise HTTPException(status_code=404,detail=f"Product not found")
    return product

@app.get('/')
def home():
    return 'welcome to the'
#catgory route          
@app.get("/categories",response_model=list[Category])
def get_categories(db:Database):
    with db.cursor(dictionary=True) as cursor:
        cursor.execute("SELECT id,name from categories ORDER BY name")
        return cursor.fetchall()
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,port=8004)

