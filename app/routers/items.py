from fastapi import APIRouter, HTTPException, Path, Query
from pydantic import BaseModel, Field
from app.logger import logger  # Импортируем логгер

router = APIRouter(prefix="/items", tags=["items"])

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
    logger.info(f"Запрос GET /items/{item_id}, q={q}")
    if item_id not in fake_db:
        logger.warning(f"Товар {item_id} не найден")
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "item": fake_db[item_id], "q": q}

@router.post("/")
def create_item(item: Item):
    logger.info(f"Создан товар: {item.name}, цена: {item.price}")
    return item

@router.put("/{item_id}", response_model=Item)
def update_item(
    item_id: int = Path(..., title="ID товара", ge=1),
    item: Item = None
):
    logger.info(f"Запрос PUT /items/{item_id} на обновление")
    if item_id not in fake_db:
        logger.warning(f"Товар {item_id} не найден для обновления")
        raise HTTPException(status_code=404, detail="Item not found")
    
    for existing_id, existing_item in fake_db.items():
        if existing_id != item_id and existing_item["name"] == item.name:
            logger.warning(f"Товар с именем '{item.name}' уже существует")
            raise HTTPException(
                status_code=400,
                detail=f"Item with name '{item.name}' already exists"
            )
    
    fake_db[item_id] = item.dict()
    logger.info(f"Товар {item_id} обновлён: {item.name}")
    return item