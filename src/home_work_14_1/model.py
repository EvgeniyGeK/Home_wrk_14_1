class Product:
    def __init__(self, name: str, description: str, price: float, quantity: int):
        """Создание класса продуктов"""
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    @classmethod
    def new_product(cls, name: str, description: str, price: float, quantity: int):
        """Класс-метод для создания и возврата нового объекта Product."""
        return cls(name, description, price, quantity)


class Category:
    """Атрибуты класса для подсчета количества"""

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list):
        """Создание категорий"""
        self.name = name
        self.description = description
        self.__products = products

        """Автоматически увеличиваем счетчики при создании новой категории"""
        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, product):
        """Добавляет объект Product в приватный список товаров."""
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Возвращает строковое представление всех товаров категории."""
        product_strings = []
        for product in self.__products:
            product_strings.append(
                f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт."
            )
        return "\n".join(product_strings)

