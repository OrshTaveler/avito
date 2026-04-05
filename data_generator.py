import random
import string
import time


def generate_seller_id():
    """Генерация sellerId в допустимом диапазоне"""
    return random.randint(111111, 999999)


def generate_name(length=10):
    """Генерация случайного имени"""
    letters = string.ascii_letters
    return "".join(random.choice(letters) for _ in range(length))


def generate_unique_name():
    """Имя с timestamp"""
    return f"item_{int(time.time() * 1000)}"


def generate_price(min_price=1, max_price=10000):
    """Генерация цены"""
    return random.randint(min_price, max_price)


def generate_statistics():
    """Генерация статистики"""
    return {
        "likes": random.randint(0, 1000),
        "viewCount": random.randint(0, 10000),
        "contacts": random.randint(0, 500),
    }


def generate_item():
    """Полный payload для создания объявления"""
    return {
        "sellerID": generate_seller_id(),
        "name": generate_name(),
        "price": generate_price(),
        "statistics": generate_statistics(),
    }
