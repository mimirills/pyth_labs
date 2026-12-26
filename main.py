"""main.py — точка входа лексического анализатора языка «Бауманец».
Вариант 12: добавлены операторы => и ..=.

Запуск:
    python main.py tests/positive_01.src
"""

import sys
from pathlib import Path

from tokens import Token
from lexer import Lexer, LexError

SEPARATOR = "—"


def print_token_table(tokens: list[Token]) -> None:
    """Печатает таблицу токенов в выровненном виде."""
    header = (f"{'№':>4}  {'Тип':<8}  {'Значение':<30}  "
              f"{'Строка':>6}  {'Столбец':>7}")
    print(header)
    print(SEPARATOR * len(header))
    for number, token in enumerate(tokens, start=1):
        print(
            f"{number:>4}  {token.type:<8}  {token.value:<30}  "
            f"{token.line:>6}  {token.col:>7}"
        )


def main() -> int:
    # путь к файлу: из аргумента командной строки или по умолчанию
    source_path = Path(sys.argv[1]) if len(sys.argv) > 1 \
        else Path("programm.bmstu")

    try:
        source = source_path.read_text(encoding="utf-8")
    except OSError as error:
        print(f"Ошибка чтения файла: {error}", file=sys.stderr)
        return 1

    print(f"Файл: {source_path}")
    print("Исходный текст:")
    print(source)

    try:
        tokens = Lexer(source).tokenize()
    except LexError as error:
        print(f"Лексическая ошибка: {error}", file=sys.stderr)
        return 1

    print("\nТаблица токенов:")
    print_token_table(tokens)
    return 0


if __name__ == "__main__":
    sys.exit(main())