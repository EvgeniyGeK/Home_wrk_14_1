class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        """Создание класса продуктов"""
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    """Атрибуты класса для подсчета количества"""

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list):
        """Создание категорий"""
        self.name = name
        self.description = description
        self.products = products

        """Автоматически увеличиваем счетчики при создании новой категории"""
        Category.category_count += 1
        Category.product_count += len(products)
