from database import SessionLocal
import models

db = SessionLocal()

# Додаємо 25 тестових товарів
for i in range(1, 26):
    product = models.Product(
        name=f"Товар №{i}",
        price=10.5 * i,
        description=f"Опис для товару номер {i}"
    )
    db.add(product)

db.commit()
db.close()
print("База даних успішно наповнена!")