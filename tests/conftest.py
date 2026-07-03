import pytest
from src.home_work_14_1.model import Category, Product

@pytest.fixture
def sample_product():
    """Фикстура для создания тестового продукта."""
    return Product("Samsung Galaxy S23", "смартфон", 80000.0, 5)
