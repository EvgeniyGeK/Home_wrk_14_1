import os

# Находим корневую директорию проекта (на два уровня выше, чем этот файл config.py)
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

# Собираем путь к data/products.json
PRODUCTS_JSON_PATH = os.path.join(ROOT_DIR, "data", "products.json")
