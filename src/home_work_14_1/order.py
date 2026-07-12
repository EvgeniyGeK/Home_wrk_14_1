from abc import ABC, abstractmethod
from src.home_work_14_1.model import Product


class AbstractOrderCategory(ABC):
    """Абстрактный класс для сущностей, содержащих товары (Заказ, Категория)."""

    @abstractmethod
    def __str__(self) -> str:
        pass

    @property
    @abstractmethod
    def total_quantity(self) -> int:
        pass