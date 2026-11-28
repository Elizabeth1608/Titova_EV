from fastapi import APIRouter, HTTPException, Path, Query
from pydantic import BaseModel, Field

router = APIRouter(prefix="/items", tags=["items"])

# Заглушка базы данных
fake_db = {1: {"name": "Foo", "price": 50.2}}

class Item(BaseModel):
    name: str = Field(..., title="Название", example="Телефон")
    price: float = Field(..., gt=0, title="Цена", example=199.99)
    is_offer: bool | None = Field(None, title="Акционный товар")

@router.get("/{item_id}")
def read_item(
    item_id: int = Path(..., title="ID товара", ge=1),
    q: str | None = Query(None, title="Поисковый запрос", max_length=50)
):
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "item": fake_db[item_id], "q": q}

@router.post("/")
def create_item(item: Item):
    return item

@router.put("/{item_id}", response_model=Item)
def update_item(
    item_id: int = Path(..., title="ID товара", ge=1),
    item: Item = None
):
    # 1. Проверка существования товара
    if item_id not in fake_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    # 2. Проверка на уникальность имени
    for existing_id, existing_item in fake_db.items():
        if existing_id != item_id and existing_item["name"] == item.name:
            raise HTTPException(
                status_code=400,
                detail=f"Item with name '{item.name}' already exists"
            )
    
    # 3. Обновление
    fake_db[item_id] = item.dict()
    return item