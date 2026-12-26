# main_parser.py — запуск парсера и печать дерева (ЛР №11)
import sys
from lab10 import tokenize, LexError
from zad11_parser import Parser, ParseError


def dump(node, indent=0):
    pad = "  " * indent
    k = node.kind
    if k == "Число":
        print(f"{pad}Число[{node.value}]")
    elif k == "Строка":
        print(f"{pad}Строка[{node.value}]")
    elif k == "Имя":
        print(f"{pad}Имя[{node.name}]")
    elif k == "БинОп":
        print(f"{pad}БинОп[{node.op}]")
        dump(node.l, indent + 1)
        dump(node.r, indent + 1)
    elif k == "УнОп":
        print(f"{pad}УнОп[{node.op}]")
        dump(node.operand, indent + 1)
    elif k == "Программа":
        print(f"{pad}Программа[{node.name}]")
        for s in node.body:
            dump(s, indent + 1)
    elif k == "Объявл":
        print(f"{pad}Объявл[{node.name} : {node.typ}]")
        if node.init is not None:
            dump(node.init, indent + 1)
    elif k == "Присв":
        print(f"{pad}Присв[{node.name} {node.op}]")
        dump(node.expr, indent + 1)
    elif k == "Если":
        print(f"{pad}Если")
        dump(node.cond, indent + 1)
        for s in node.then:
            dump(s, indent + 1)
        if node.els:
            print(f"{pad}иначе")
            for s in node.els:
                dump(s, indent + 1)
    elif k == "Пока":
        print(f"{pad}Пока")
        dump(node.cond, indent + 1)
        for s in node.body:
            dump(s, indent + 1)
    elif k == "Печать":
        print(f"{pad}Печать")
        for a in node.args:
            dump(a, indent + 1)
    elif k == "Возврат":
        print(f"{pad}Возврат")
        if node.expr is not None:
            dump(node.expr, indent + 1)
    elif k == "Блок":
        print(f"{pad}Блок")
        for s in node.body:
            dump(s, indent + 1)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "tests_parser/example.src"
    try:
        src = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"Ошибка чтения файла: {e}", file=sys.stderr)
        return 1
    try:
        toks = tokenize(src)
        tree = Parser(toks).parse_program()
    except (LexError, ParseError) as e:
        print(e, file=sys.stderr)
        return 1
    dump(tree)
    return 0


if __name__ == "__main__":
    sys.exit(main())