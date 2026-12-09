"""Инструмент командной строки для конфигурационного языка."""
import sys
import argparse
from lark import Lark
from src.evaluator import EvalTransformer, build_xml


def main():
    """Основная логика CLI."""
    parser = argparse.ArgumentParser(
        description="Транслятор учебного языка в XML"
    )
    parser.add_argument(
        "-o", "--output", required=True, help="Путь к XML-файлу"
    )
    args = parser.parse_args()

    try:
        with open("src/grammar.lark", "r", encoding="utf-8") as f:
            grammar = f.read()
    except FileNotFoundError:
        print("Ошибка: файл грамматики не найден.", file=sys.stderr)
        sys.exit(1)

    text = sys.stdin.read()
    if not text.strip():
        print("Ошибка: пустой ввод.", file=sys.stderr)
        sys.exit(1)

    try:
        lark_parser = Lark(grammar, start="start", parser="lalr")
        tree = lark_parser.parse(text)
        transformer = EvalTransformer()
        ast = transformer.transform(tree)

        xml_content = build_xml(ast)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(xml_content)
        print(f"Успех! XML сохранён в {args.output}")

    except Exception as e:
        print(f"Ошибка трансляции: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
