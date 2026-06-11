# services/product_service.py
from typing import List, Optional
from domain.product import Product
from repositories.base import ProductRepository

class ProductService:

    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def get_available_products(self) -> List[Product]:
        return self.repository.find_available()

    def add_product(self, name: str, price: float, stock: int) -> Product:
        if price <= 0:
            raise ValueError("Price must be greater than zero")
        if stock < 0:
            raise ValueError("Stock cannot be negative")
        product = Product(id=None, name=name, price=price, stock=stock)
        return self.repository.save(product)

    def apply_discount_to_all(self, percentage: float) -> List[Product]:
        products = self.repository.find_all()
        updated = []
        for product in products:
            discounted = product.apply_discount(percentage)
            updated.append(self.repository.save(discounted))
        return updated

    def remove_product(self, product_id: int) -> None:
        product = self.repository.find_by_id(product_id)
        if product is None:
            raise ValueError(f"Product with id {product_id} not found")
        self.repository.delete(product_id)