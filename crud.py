from sqlalchemy.orm import Session
import models

def get_products(db: Session, skip: int = 0, limit: int = 10):
    total = db.query(models.Product).count()
    items = db.query(models.Product).offset(skip).limit(limit).all()
    return total, items