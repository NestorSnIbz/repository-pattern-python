# repositories/sqlite_repository.py
import sqlite3
from typing import List, Optional
from domain.product import Product
from repositories.base import ProductRepository

class SQLiteProductRepository(ProductRepository):

    def __init__(self, db_path: str = "store.db"):
        self.db_path = db_path
        self._init_db()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        with self._get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL,
                    stock INTEGER NOT NULL
                )
            """)

    def _row_to_product(self, row) -> Product:
        return Product(id=row[0], name=row[1], price=row[2], stock=row[3])

    def find_by_id(self, product_id: int) -> Optional[Product]:
        with self._get_connection() as conn:
            cursor = conn.execute(
                "SELECT id, name, price, stock FROM products WHERE id = ?",
                (product_id,)
            )
            row = cursor.fetchone()
            return self._row_to_product(row) if row else None

    def find_all(self) -> List[Product]:
        with self._get_connection() as conn:
            cursor = conn.execute("SELECT id, name, price, stock FROM products")
            return [self._row_to_product(row) for row in cursor.fetchall()]

    def find_available(self) -> List[Product]:
        with self._get_connection() as conn:
            cursor = conn.execute(
                "SELECT id, name, price, stock FROM products WHERE stock > 0"
            )
            return [self._row_to_product(row) for row in cursor.fetchall()]

    def save(self, product: Product) -> Product:
        with self._get_connection() as conn:
            if product.id is None:
                cursor = conn.execute(
                    "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
                    (product.name, product.price, product.stock)
                )
                return Product(cursor.lastrowid, product.name, product.price, product.stock)
            else:
                conn.execute(
                    "UPDATE products SET name=?, price=?, stock=? WHERE id=?",
                    (product.name, product.price, product.stock, product.id)
                )
                return product

    def delete(self, product_id: int) -> None:
        with self._get_connection() as conn:
            conn.execute("DELETE FROM products WHERE id = ?", (product_id,))