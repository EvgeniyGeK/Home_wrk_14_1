class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        # Создание класса продуктов
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

class Category:
    def __init__(self, name: str, description: str, products: list):
        # Создание категорий
        self.name = name
        self.description = description
        self.products = products