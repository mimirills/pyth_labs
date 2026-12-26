# check.py — самопроверка парсера (18 проверок)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lexer import tokenize, LexError
from zad11_parser import Parser, ParseError

OK = 0
FAIL = 0


def check(name, cond):
    global OK, FAIL
    if cond:
        OK += 1
        print(f"  OK   {name}")
    else:
        FAIL += 1
        print(f"  FAIL {name}")


def parse(src):
    return Parser(tokenize(src)).parse_program()


def main():
    t = parse("программа p { } конец")
    check("пустая программа", t.kind == "Программа" and t.body == [])

    t = parse("программа p { x : целое; } конец")
    check("объявление без init",
          t.body[0].kind == "Объявл" and t.body[0].init is None)

    t = parse("программа p { x : целое = 5; } конец")
    check("объявление с init",
          t.body[0].init.kind == "Число" and t.body[0].init.value == 5)

    t = parse("программа p { x = 1; } конец")
    check("присв =", t.body[0].kind == "Присв" and t.body[0].op == "=")

    t = parse("программа p { x += 1; y -= 2; } конец")
    check("присв += / -=", t.body[0].op == "+=" and t.body[1].op == "-=")

    t = parse("программа p { x = 2 + 3 * 4; } конец")
    e = t.body[0].expr
    check("приоритет * над +", e.op == "+" and e.r.op == "*")

    t = parse("программа p { x = 1 - 2 - 3; } конец")
    e = t.body[0].expr
    check("левая ассоциативность -",
          e.op == "-" and e.l.op == "-")

    t = parse("программа p { x = -5; } конец")
    check("унарный минус", t.body[0].expr.kind == "УнОп")

    t = parse("программа p { x = (1 + 2) * 3; } конец")
    e = t.body[0].expr
    check("скобки", e.op == "*" and e.l.op == "+")

    t = parse("программа p { если x < 10 { y = 1; } } конец")
    check("если без иначе",
          t.body[0].kind == "Если" and t.body[0].els is None)

    t = parse("программа p { если x < 10 { y = 1; } иначе { y = 2; } } конец")
    check("если с иначе", t.body[0].els is not None)

    t = parse("программа p { пока x < 10 { x += 1; } } конец")
    check("пока", t.body[0].kind == "Пока")

    t = parse("программа p { печать; } конец")
    check("печать;", t.body[0].kind == "Печать" and t.body[0].args == [])

    t = parse("программа p { печать(1, 2); } конец")
    check("печать(1, 2)", len(t.body[0].args) == 2)

    t = parse("программа p { возврат; } конец")
    check("возврат;", t.body[0].expr is None)

    t = parse("программа p { { x = 1; } } конец")
    check("блок", t.body[0].kind == "Блок")

    try:
        parse("программа p { }")
        check("ошибка: нет конца", False)
    except ParseError as e:
        check("ошибка: нет конца", "конец" in e.msg)

    try:
        parse("программа p { x = 1 } конец")
        check("ошибка: нет ;", False)
    except ParseError:
        check("ошибка: нет ;", True)

    print(f"\nИтого: {OK} OK, {FAIL} FAIL")
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    sys.exit(main())