from fastapi import FastAPI
from pydantic import BaseModel
from logic.products import get_products, add_product_to_db

web_app = FastAPI()

class NewProduct(BaseModel):
    name: str
    price: float

@web_app.get("/products")
def root():
    # Теперь это вернет данные из fake_db
    products = get_products() 
    return {"products": products}

@web_app.post("/products")
def create_product(product: NewProduct):
    # Теперь это сохранит данные в fake_db
    result = add_product_to_db(product.name, product.price)
    return result