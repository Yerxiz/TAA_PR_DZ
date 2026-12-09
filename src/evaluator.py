"""Модуль вычисления AST и генерации XML."""
from lark import Transformer


class EvalTransformer(Transformer):
    """Класс для обхода дерева разбора и вычисления значений."""

    def __init__(self):
        """Инициализация таблицы констант."""
        super().__init__()
        self.constants = {}

    def start(self, items):
        """Корневой узел. Возвращает список всех инструкций."""
        return items

    def number(self, items):
        """Преобразование числового токена во float."""
        return float(items[0])

    def name_ref(self, items):
        """Получение значения константы по имени."""
        name = str(items[0])
        if name not in self.constants:
            raise ValueError(f"Неизвестная константа: {name}")
        return self.constants[name]

    def add(self, items):
        """Сложение."""
        return items[0] + items[1]

    def sub(self, items):
        """Вычитание."""
        return items[0] - items[1]

    def mul(self, items):
        """Умножение."""
        return items[0] * items[1]

    def mod_func(self, items):
        """Вычисление остатка от деления."""
        return items[0] % items[1]

    def array(self, items):
        """Создание массива."""
        return list(items)

    def assignment(self, items):
        """Обработка объявления константы."""
        name = str(items[0])
        value = items[1]
        self.constants[name] = value
        return (name, value)

    def calculation(self, items):
        """Обработка константного выражения верхнего уровня."""
        return ("RESULT", items[0])

    def calc_value(self, items):
        """Обработка выражения в квадратных скобках."""
        return items[0]


def build_xml(assignments):
    """Генерация итогового XML-дерева."""
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<config>']
    for name, value in assignments:
        lines.extend(_format_xml_node(name, value))
    lines.append('</config>')
    return "\n".join(lines)


def _format_xml_node(name, value, indent=1):
    """Форматирование одного узла XML с учетом отступов."""
    pad = "  " * indent
    lines = []
    if isinstance(value, float):
        lines.append(f"{pad}<{name}>{value}</{name}>")
    elif isinstance(value, list):
        lines.append(f"{pad}<{name}>")
        lines.append(f"{pad}  <array>")
        for item in value:
            lines.extend(_format_xml_node("item", item, indent + 2))
        lines.append(f"{pad}  </array>")
        lines.append(f"{pad}</{name}>")
    return lines
