import json
from unittest.mock import mock_open, patch

import pytest

from src.home_work_14_1.model import Category, Product
from src.home_work_14_1.utils_json import load_data


def test_product_init(sample_product):
    """Тест корректности инициализации объекта Product."""
    assert sample_product.name == "Samsung Galaxy S23"
    assert sample_product.description == "смартфон"
    assert sample_product.price == 80000.0
    assert sample_product.quantity == 5


def test_category_init(sample_category, sample_product):
    """Тест корректности инициализации объекта Category."""
    assert sample_category.name == "Электроника"
    assert sample_category.description == "Смартфоны и гаджеты"
    assert sample_category.products == [sample_product]


def test_category_counters(sample_product):
    """Тест корректности подсчета количества категорий и продуктов."""
    Category.category_count = 0
    Category.product_count = 0

    Category("Электроника", "Гаджеты", [sample_product])
    assert Category.category_count == 1
    assert Category.product_count == 1

    product2 = Product("Iphone 15", "смартфон", 95000.0, 3)
    Category("Телефоны", "Apple", [sample_product, product2])

    assert Category.category_count == 2
    assert Category.product_count == 3


def test_load_data():
    """Тест корректности загрузки данных и создания объектов из JSON-строки."""
    test_json_data = json.dumps(
        [
            {
                "name": "Книги",
                "description": "Печатная продукция",
                "products": [
                    {
                        "name": "Изучаем Python",
                        "description": "Учебник",
                        "price": 1500.0,
                        "quantity": 10,
                    }
                ],
            }
        ]
    )

    with patch("builtins.open", mock_open(read_data=test_json_data)):
        result = load_data()

    assert len(result) == 1
    assert isinstance(result[0], Category)
    assert result[0].name == "Книги"
