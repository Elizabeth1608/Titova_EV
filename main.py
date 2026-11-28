from fastapi import FastAPI
from app.config import Settings
from app.routers.items import router as items_router

settings = Settings()

app = FastAPI(title=settings.app_name)

# Подключаем роутер для товаров
app.include_router(items_router)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get("/info")
def get_info():
    return {
        "app_name": settings.app_name,
        "admin_email": settings.admin_email,
        "items_per_page": settings.items_per_page
    }