# Задача 1: Правильное имя для теста
def test_example():
    pass

# Задача 2: Использование assert
def test_addition():
    assert 5 + 5 == 10

# Задача 3: Тестирование предоставленной функции
def to_lowercase(text: str):
    return text.lower()

def test_string_conversion():
    assert to_lowercase("PyTest Is Awesome!") == "pytest is awesome!"

# Задача 4: Поиск бага с помощью теста
def is_negative(number):
    return number.is_integer()

def test_find_the_bug():
    assert is_negative(-10) == False

# Задача 5: Тестирование кода из другого «модуля»
from src.text_utils import reverse_string

def test_string_reversal():
    assert reverse_string("hello") == "olleh"