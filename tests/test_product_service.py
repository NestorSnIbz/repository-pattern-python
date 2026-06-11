# tests/test_product_service.py
import pytest
from repositories.in_memory import InMemoryProductRepository
from services.product_service import ProductService

@pytest.fixture
def service():
    repo = InMemoryProductRepository()
    return ProductService(repo)

def test_add_product(service):
    product = service.add_product("Laptop", 999.99, 10)
    assert product.id is not None
    assert product.name == "Laptop"

def test_price_must_be_positive(service):
    with pytest.raises(ValueError):
        service.add_product("Invalid Product", -50, 5)

def test_get_available_products(service):
    service.add_product("In Stock", 100.0, 5)
    service.add_product("Out of Stock", 50.0, 0)

    available = service.get_available_products()

    assert len(available) == 1
    assert available[0].name == "In Stock"

def test_apply_discount(service):
    service.add_product("Television", 1000.0, 3)

    discounted = service.apply_discount_to_all(10)

    assert discounted[0].price == 900.0