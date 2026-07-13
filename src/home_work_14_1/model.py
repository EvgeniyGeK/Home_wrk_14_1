from abc import ABC, abstractmethod

from src.home_work_14_1.order import AbstractOrderCategory
from src.home_work_14_1.exceptions import ZeroQuantityProductError


class BaseProduct(ABC):

    @abstractmethod
    def __init__(self, name: str, description: str, price: float, quantity: int):
        """Методы для абстрактного класса"""
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    @abstractmethod
    def __str__(self) -> str:
        pass


class LogMixin:
    name: str
    description: str
    price: float
    quantity: int

    def __init__(
        self, name: str, description: str, price: float, quantity: int, *args, **kwargs
    ):
        """Сначала вызываем конструкторы классов в цепочке наследования, печатаем информацию о них в консоль"""
        super().__init__(name, description, price, quantity, *args, **kwargs)
        print(f"Был создан объект: {self.__repr__()}")

    def __repr__(self) -> str:
        """Возвращает строковое представление объекта"""
        return f"{self.__class__.__name__}('{self.name}', '{self.description}', {self.price}, {self.quantity})"


class Product(LogMixin, BaseProduct):
    def __init__(self, name: str, description: str, price: float, quantity: int):
        """Передали основные свойства продукта в абстрактный класс, оставили только уникальную логику для цены"""
        self.__price = price

        super().__init__(name, description, price, quantity)

    def __str__(self) -> str:
        """Возвращает строковое представление продукта."""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other):
        """Складывает стоимость товаров только если они строго одного класса."""
        if type(self) is type(other):
            total_self = self.price * self.quantity
            total_other = other.price * other.quantity
            return total_self + total_other

        return NotImplemented

    @classmethod
    def new_product(
        cls,
        name: str,
        description: str,
        price: float,
        quantity: int,
        products_list: list = None,
    ):
        """Класс-метод для создания и возврата нового объекта Product."""
        if products_list:
            for existing_product in products_list:
                if existing_product.name == name:
                    existing_product.quantity += quantity
                    if price > existing_product.price:
                        existing_product.price = price
                    return existing_product
        return cls(name, description, price, quantity)

    @property
    def price(self) -> float:
        """Геттер для получения приватной цены товара."""
        return self.__price

    @price.setter
    def price(self, new_price: float):
        """Сеттер для валидации и установки новой цены товара с подтверждением снижения."""
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        elif new_price < self.__price:
            user_answer = input(
                f"Вы уверены, что хотите снизить цену товара с {self.__price} до {new_price} руб.? (y/n): "
            )
            if user_answer.lower() == "y":
                self.__price = new_price
                print("Цена успешно снижена.")
            else:
                print("Действие отменено. Цена осталась прежней.")
        else:
            self.__price = new_price


class Category(AbstractOrderCategory):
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
        """Добавляет продукт в категорию с полной обработкой исключений."""
        if not isinstance(product, Product):
            raise TypeError(
                "В категорию можно добавлять только продукты или их наследников!"
            )

        try:
            if product.quantity == 0:
                raise ZeroQuantityProductError()
        except ZeroQuantityProductError as e:
            print(f"Ошибка добавления: {e}")
        else:
            self.__products.append(product)
            Category.product_count += 1
            print("Товар успешно добавлен.")
        finally:
            print("Обработка добавления товара завершена.")

    def middle_price(self) -> float:
        """Подсчитывает и возвращает средний ценник всех товаров в категории.
        Если товаров нет, перехватывает деление на ноль и возвращает 0.
        """
        try:
            total_price = sum(product.price for product in self.__products)
            return total_price / len(self.__products)
        except ZeroDivisionError:
            return 0.0

    @property
    def total_quantity(self) -> int:
        """Реализуем обязательное свойство из абстрактного класса."""
        return sum(product.quantity for product in self.__products)

    def __str__(self) -> str:
        """Возвращает строковое представление категории с подсчетом всех штук на складе."""
        return f"{self.name}, количество продуктов: {self.total_quantity} шт."

    @property
    def products(self) -> str:
        """Оптимизированный геттер с использованием __str__ продукта."""
        return "\n".join([str(product) for product in self.__products])

    @property
    def raw_products(self) -> list:
        """Возвращает сырой список объектов продуктов."""
        return self.__products


class CategoryIterator:

    def __init__(self, category_obj):
        """Новый вспомогательный класс, с помощью которого можно перебирать товары одной категории, в цикле for"""
        self.__products = category_obj.raw_products
        self.__index = 0

    def __iter__(self):
        """Метод __iter__ возвращает сам объект-итератор"""
        return self

    def __next__(self):
        """Перемещаемся по списку"""
        if self.__index < len(self.__products):
            product = self.__products[self.__index]
            self.__index += 1
            return product
        else:
            raise StopIteration
