from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, get_db

# Створюємо таблиці в БД (для навчання)
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/product", response_model=schemas.PaginatedProductsResponse)
def read_products(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * size
    total, items = crud.get_products(db, skip=skip, limit=size)
    
    return {
        "total": total,
        "page": page,
        "size": size,
        "items": items
    }