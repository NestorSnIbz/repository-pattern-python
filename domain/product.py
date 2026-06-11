# domain/product.py
from dataclasses import dataclass
from typing import Optional

@dataclass
class Product:
    id: Optional[int]
    name: str
    price: float
    stock: int

    def is_available(self) -> bool:
        return self.stock > 0

    def apply_discount(self, percentage: float) -> "Product":
        if not 0 < percentage < 100:
            raise ValueError("The discount must be between 0 and 100")
        new_price = round(self.price * (1 - percentage / 100), 2)
        return Product(self.id, self.name, new_price, self.stock)