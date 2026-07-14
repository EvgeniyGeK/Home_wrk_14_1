import json
from unittest.mock import mock_open, patch

import pytest

from src.home_work_14_1.exceptions import ZeroQuantityProductError
from src.home_work_14_1.lawn_grass import LawnGrass
from src.home_work_14_1.model import Category, CategoryIterator, Product
from src.home_work_14_1.order import Order
from src.home_work_14_1.smartphone import Smartphone
from src.home_work_14_1.utils_json import load_data


def test_new_product_creation():
    """Тест создания абсолютно нового продукта через класс-метод."""
    prod = Product.new_product("Iphone 15", "Флагман", 100000.0, 3)
    assert prod.name == "Iphone 15"
    assert prod.price == 100000.0
    assert prod.quantity == 3


def test_new_product_duplicate_higher_price():
    """Тест складывания остатков и выбор большей цены."""
    p1 = Product("Iphone 15", "Старый", 90000.0, 2)
    products_list = [p1]

    updated_prod = Product.new_product("Iphone 15", "Новый", 100000.0, 3, products_list)

    assert updated_prod.quantity == 5  # 2 + 3
    assert updated_prod.price == 100000.0


def test_new_product_duplicate_lower_price():
    """Тест складывания остатков и сохранение старой большей цены."""
    p1 = Product("Iphone 15", "Старый", 100000.0, 2)
    products_list = [p1]

    updated_prod = Product.new_product("Iphone 15", "Новый", 80000.0, 4, products_list)

    assert updated_prod.quantity == 6
    assert updated_prod.price == 100000.0


def test_price_setter_invalid(sample_product, capsys):
    """Тест установки некорректной цены (<= 0)."""
    sample_product.price = -500
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert sample_product.price == 80000.0


def test_price_setter_increase(sample_product):
    """Тест обычного повышения цены (без input)."""
    sample_product.price = 85000.0
    assert sample_product.price == 85000.0


def test_price_setter_decrease_confirm(sample_product, monkeypatch, capsys):
    """Тест снижения цены с подтверждением 'y'."""
    monkeypatch.setattr("builtins.input", lambda _: "y")

    sample_product.price = 75000.0
    captured = capsys.readouterr()

    assert "Цена успешно снижена" in captured.out
    assert sample_product.price == 75000.0


def test_price_setter_decrease_reject(sample_product, monkeypatch, capsys):
    """Тест отмены снижения цены при вводе 'n'."""
    monkeypatch.setattr("builtins.input", lambda _: "n")

    sample_product.price = 75000.0
    captured = capsys.readouterr()

    assert "Действие отменено" in captured.out
    assert sample_product.price == 80000.0


def test_load_data():
    """Тест корректности загрузки данных из JSON через патч."""
    test_json_data = json.dumps(
        [
            {
                "name": "Книги",
                "description": "Печать",
                "products": [
                    {
                        "name": "Python",
                        "description": "Учебник",
                        "price": 1500.0,
                        "quantity": 10,
                    }
                ],
            }
        ]
    )

    with patch("builtins.open", mock_open(read_data=test_json_data)):
        result = load_data("fake_path.json")

    assert len(result) == 1
    assert isinstance(result[0], Category)
    assert result[0].name == "Книги"


def test_product_str(sample_product):
    """Тест строкового отображения продукта (__str__)."""
    assert str(sample_product) == "Samsung Galaxy S23, 80000.0 руб. Остаток: 5 шт."


def test_category_str(sample_category):
    """Тест строкового отображения категории (__str__)."""
    assert str(sample_category) == "Электроника, количество продуктов: 5 шт."


def test_product_add():
    """Тест сложения двух продуктов (__add__)."""
    prod_a = Product("Смартфон", "Описание", 100.0, 10)
    prod_b = Product("Чехол", "Описание", 200.0, 2)

    assert prod_a + prod_b == 1400.0


def test_category_iterator(sample_category):
    """Тест работы итератора CategoryIterator."""
    new_prod = Product("Iphone 15", "Флагман", 95000.0, 3)
    sample_category.add_product(new_prod)

    iterator = CategoryIterator(sample_category)
    products_from_iterator = [prod for prod in iterator]

    assert len(products_from_iterator) == 2
    assert products_from_iterator[0].name == "Samsung Galaxy S23"
    assert products_from_iterator[1].name == "Iphone 15"


def test_smartphone_init():
    """Тест корректности инициализации объекта Smartphone."""
    phone = Smartphone(
        name="iPhone 15",
        description="Флагман Apple",
        price=100000.0,
        quantity=5,
        efficiency=4.5,
        model="Pro",
        memory=256,
        color="Titanium",
    )
    assert phone.name == "iPhone 15"
    assert phone.efficiency == 4.5
    assert phone.memory == 256
    assert phone.color == "Titanium"
    assert str(phone) == "iPhone 15, 100000.0 руб. Остаток: 5 шт."


def test_lawn_grass_init():
    """Тест корректности инициализации объекта LawnGrass."""
    grass = LawnGrass(
        name="Изумруд",
        description="Быстрорастущая трава",
        price=500.0,
        quantity=20,
        country="Россия",
        germination_period="10 дней",
        color="Зеленый",
    )
    assert grass.name == "Изумруд"
    assert grass.country == "Россия"
    assert grass.germination_period == "10 дней"


def test_add_products_same_class():
    """Тест успешного сложения товаров одного класса."""
    phone1 = Smartphone("iPhone 15", "Apple", 100000.0, 2, 4.5, "Pro", 256, "Silver")
    phone2 = Smartphone("iPhone 14", "Apple", 80000.0, 3, 4.0, "Base", 128, "Black")

    # 100000 * 2 + 80000 * 3 = 200000 + 240000 = 440000.0
    assert phone1 + phone2 == 440000.0


def test_add_products_different_classes_raises_type_error():
    """Тест: сложение разных классов автоматически вызывает TypeError."""
    phone = Smartphone("iPhone 15", "Apple", 100000.0, 2, 4.5, "Pro", 256, "Silver")
    grass = LawnGrass("Изумруд", "Трава", 500.0, 20, "Россия", "10 дней", "Зеленый")

    with pytest.raises(TypeError):
        phone + grass


def test_category_add_product_validation(sample_category):
    """Тест защиты метода add_product от добавления посторонних объектов."""
    phone = Smartphone("iPhone 15", "Apple", 100000.0, 2, 4.5, "Pro", 256, "Silver")

    sample_category.add_product(phone)

    with pytest.raises(TypeError):
        sample_category.add_product("Не товар, а просто строка")


def test_log_mixin_output(capsys):
    """Проверяем, что миксин автоматически печатает лог при создании продукта."""
    p = Product("Тест Лог", "Описание лога", 1000.0, 10)

    captured = capsys.readouterr()

    assert (
        "Был создан объект: Product('Тест Лог', 'Описание лога', 1000.0, 10)"
        in captured.out
    )


def test_order_creation(sample_product):
    """Тест корректности инициализации объекта Order (Заказ)."""
    order = Order(sample_product, 2)

    assert order.product == sample_product
    assert order.total_quantity == 2
    # 80000 * 2 = 160000.0
    assert order.total_price == 160000.0
    assert (
        str(order)
        == "Заказ: Samsung Galaxy S23, 2 шт. Итоговая стоимость: 160000.0 руб."
    )


def test_order_invalid_product():
    """Тест на запрет оформления объекта постороннего класса."""
    with pytest.raises(TypeError):
        Order("Просто строка вместо товара", 5)


def test_category_middle_price(sample_category):
    """Тест расчета средней цены, когда в категории есть товары."""
    assert sample_category.middle_price() == 80000.0


def test_category_middle_price_empty():
    """Тест обработки средняя цена пустой категории равна 0."""
    empty_category = Category("Пустая", "Без товаров", [])
    assert empty_category.middle_price() == 0.0


def test_add_product_zero_quantity_logs(sample_category, capsys):
    """Тест проверки перехвата ZeroQuantityProductError и логирования"""
    zero_product = Product("Брак", "Сломанный телефон", 50000.0, 0)
    sample_category.add_product(zero_product)
    captured = capsys.readouterr()
    assert (
        "Ошибка добавления: Товар с нулевым количеством не может быть добавлен"
        in captured.out
    )
    assert "Обработка добавления товара завершена." in captured.out
    assert "Товар успешно добавлен." not in captured.out


def test_add_product_success_logs(sample_category, capsys):
    """Тест проверки успешного добавления товара и логирования try-else-finally."""
    good_product = Product("Новинка", "Свежий телефон", 60000.0, 5)

    sample_category.add_product(good_product)
    captured = capsys.readouterr()
    assert "Товар успешно добавлен." in captured.out
    assert "Обработка добавления товара завершена." in captured.out
