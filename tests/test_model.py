def test_product_init(sample_product):
    """Тест корректности инициализации объекта Product."""
    assert sample_product.name == "Samsung Galaxy S23"
    assert sample_product.description == "смартфон"
    assert sample_product.price == 80000.0
    assert sample_product.quantity == 5