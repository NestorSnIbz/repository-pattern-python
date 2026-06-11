# main.py
from repositories.sqlite_repository import SQLiteProductRepository
from services.product_service import ProductService

# In production, we use SQLite (or PostgreSQL, MongoDB, etc.)
repo = SQLiteProductRepository("store.db")
service = ProductService(repo)

# Add products
service.add_product("Laptop Pro", 1299.99, 15)
service.add_product("Wireless Mouse", 29.99, 100)
service.add_product("4K Monitor", 499.99, 0)  # Out of stock

# Display available products
available = service.get_available_products()
print(f"Available products: {len(available)}")

for p in available:
    print(f"  - {p.name}: ${p.price}")

# Apply a 15% discount
service.apply_discount_to_all(15)

print("\nAfter applying a 15% discount:")

for p in service.get_available_products():
    print(f"  - {p.name}: ${p.price}")