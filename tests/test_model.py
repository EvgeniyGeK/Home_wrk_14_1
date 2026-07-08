import json
from unittest.mock import mock_open, patch

import pytest

from src.home_work_14_1.model import Category, Product
from src.home_work_14_1.utils_json import load_data


def test_category_add_product(sample_category):
    """Тест приватного добавления товара через add_product."""
    new_prod = Product("Xiaomi", "бюджетный", 20000.0, 10)

    sample_category.add_product(new_prod)

    expected_output = (
        "Samsung Galaxy S23, 80000.0 руб. Остаток: 5 шт.\n"
        "Xiaomi, 20000.0 руб. Остаток: 10 шт."
    )
    assert sample_category.products == expected_output