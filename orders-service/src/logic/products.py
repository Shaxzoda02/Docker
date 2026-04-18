from fastapi import HTTPException

# Временная база данных в оперативной памяти
fake_db = [
    {"id": 1, "name": "Tomato", "price": 1.9},
    {"id": 2, "name": "Potato", "price": 2.1}
]

def get_products():
    """Просто возвращает текущий список товаров"""
    return fake_db

def add_product_to_db(name: str, price: float):
    """Проверяет дубликаты и добавляет в локальный список"""
    
    # 1. Проверка на дубликат
    for product in fake_db:
        if product["name"] == name and product["price"] == price:
            raise HTTPException(
                status_code=400, 
                detail=f"Товар '{name}' с ценой {price} уже есть в списке!"
            )

    # 2. Генерация ID
    if fake_db:
        new_id = max(p["id"] for p in fake_db) + 1
    else:
        new_id = 1
    
    if new_id > 999999:
        raise HTTPException(status_code=400, detail="Лимит ID исчерпан")
        
    # 3. Добавление в список
    new_product = {
        "id": new_id,
        "name": name,
        "price": price
    }
    fake_db.append(new_product)
    
    return {
        "message": "Товар временно сохранен (без БД)!",
        "product_id": new_id
    }