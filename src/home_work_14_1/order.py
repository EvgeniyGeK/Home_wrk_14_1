from abc import ABC, abstractmethod

# from src.home_work_14_1.model import Product


class AbstractOrderCategory(ABC):
    """Абстрактный класс для сущностей, содержащих товары (Заказ, Категория)."""

    @abstractmethod
    def __str__(self) -> str:
        pass

    @property
    @abstractmethod
    def total_quantity(self) -> int:
        pass


class Order(AbstractOrderCategory):
    """Класс для оформления заказа на один товар."""

    def __init__(self, product, quantity_to_buy: int):
        from src.home_work_14_1.model import Product

        if not isinstance(product, Product):
            raise TypeError(
                "Заказ можно оформить только на товар класса Product или его наследников!"
            )

        self.product = product
        self.quantity_to_buy = quantity_to_buy
        self.total_price = product.price * quantity_to_buy

    @property
    def total_quantity(self) -> int:
        return self.quantity_to_buy

    def __str__(self) -> str:
        return f"Заказ: {self.product.name}, {self.quantity_to_buy} шт. Итоговая стоимость: {self.total_price} руб."
