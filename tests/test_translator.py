"""Тесты для транслятора."""
import pytest
from lark import Lark
from src.evaluator import EvalTransformer


@pytest.fixture
def parser():
    """Фикстура для загрузки грамматики."""
    with open("src/grammar.lark", "r", encoding="utf-8") as f:
        grammar = f.read()
    return Lark(grammar, start="start", parser="lalr")


def evaluate(parser, text):
    """Вспомогательная функция для вычисления AST."""
    tree = parser.parse(text)
    transformer = EvalTransformer()
    return transformer.transform(tree)


def test_addition(parser):
    result = evaluate(parser, "A = [ 1.0 + 2.5 ]")
    assert result[0][1] == 3.5


def test_subtraction(parser):
    result = evaluate(parser, "A = [ 5.0 - 2.0 ]")
    assert result[0][1] == 3.0


def test_multiplication(parser):
    result = evaluate(parser, "A = [ 2.0 * 3.0 ]")
    assert result[0][1] == 6.0


def test_mod(parser):
    result = evaluate(parser, "A = [ mod( 10.0, 3.0 ) ]")
    assert result[0][1] == 1.0


def test_array(parser):
    result = evaluate(parser, "A = ( 1.0, 2.0, 3.0 )")
    assert result[0][1] == [1.0, 2.0, 3.0]


def test_comments(parser):
    text = "; single\n%{ multi\nline %}\nA = 1.5"
    result = evaluate(parser, text)
    assert result[0][1] == 1.5
