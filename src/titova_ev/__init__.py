from fastapi import FastAPI
from app.routers.items import router as items_router

app = FastAPI()

# Подключение роутер для товаров
app.include_router(items_router)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}