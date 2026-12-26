# tokens.py — типы токенов и словарь ключевых слов
# Для ЛР №11 (парсер языка «Бауманец»)

from dataclasses import dataclass

# Константы типов токенов — их импортирует парсер
KW, ID, INT, FLOAT, STR, OP, SEP, EOF = (
    "KW", "ID", "INT", "FLOAT", "STR", "OP", "SEP", "EOF")


@dataclass
class Token:
    type: str      # KW, ID, INT, FLOAT, STR, OP, SEP, EOF
    value: str     # исходный текст лексемы
    line: int      # номер строки (с 1)
    col: int       # номер столбца (с 1)

    def __repr__(self) -> str:
        return f"{self.type}({self.value!r}) [{self.line}:{self.col}]"


# Ключевые слова языка «Бауманец» (для парсера ЛР №11).
# «конец» сюда намеренно не входит: парсер проверяет его
# по значению (может быть KW или ID).
KEYWORDS = {
    "программа", "если", "иначе", "пока", "печать", "возврат",
    "целое", "цел", "вещ", "вещественное", "строка",
}


class LexError(Exception):
    """Ошибка лексического анализа с координатами (строка, столбец)."""

    def __init__(self, msg, line, col):
        super().__init__(msg)
        self.msg = msg
        self.line = line
        self.col = col

    def where(self):
        return f"[{self.line}:{self.col}]"

    def __str__(self):
        return f"LexError {self.where()}: {self.msg}"