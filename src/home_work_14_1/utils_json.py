import json
from typing import List

from config import PRODUCTS_JSON_PATH
from src.home_work_14_1.model import Category, Product


def load_data(file_path=PRODUCTS_JSON_PATH):
    """Загружает данные из JSON-файла и инициализирует объекты классов."""
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    categories = []
    for category_data in data:
        products_list = []
        for product_data in category_data["products"]:
            new_product = Product.new_product(
                name=product_data["name"],
                description=product_data["description"],
                price=product_data["price"],
                quantity=product_data["quantity"],
            )
            if new_product not in products_list:
                products_list.append(new_product)


        category = Category(
            name=category_data["name"],
            description=category_data["description"],
            products=products_list,
        )
        categories.append(category)

    return categories
