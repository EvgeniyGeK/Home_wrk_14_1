import pytest
from src.home_work_14_1.model import Category, Product

@pytest.fixture
def sample_product():
    """Фикстура для создания тестового продукта."""
    return Product("Samsung Galaxy S23", "смартфон", 80000.0, 5)


@pytest.fixture
def sample_category(sample_product):
    """Фикстура для создания тестовой категории."""
    Category.category_count = 0
    Category.product_count = 0
    return Category(
        "Электроника", "Смартфоны и гаджеты", [sample_product]
    )