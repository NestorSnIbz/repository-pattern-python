# repositories/in_memory.py
from typing import Dict, List, Optional
from domain.product import Product
from repositories.base import ProductRepository

class InMemoryProductRepository(ProductRepository):

    def __init__(self):
        self._store: Dict[int, Product] = {}
        self._next_id = 1

    def find_by_id(self, product_id: int) -> Optional[Product]:
        return self._store.get(product_id)

    def find_all(self) -> List[Product]:
        return list(self._store.values())

    def find_available(self) -> List[Product]:
        return [p for p in self._store.values() if p.is_available()]

    def save(self, product: Product) -> Product:
        if product.id is None:
            product = Product(self._next_id, product.name, product.price, product.stock)
            self._next_id += 1
        self._store[product.id] = product
        return product

    def delete(self, product_id: int) -> None:
        self._store.pop(product_id, None)