from random import randint
from collections import Counter

IN_FILE  = "lab6_v12_lab5_in.txt"
OUT_FILE = "lab6_v12_lab5_out.txt"

m = int(input("m = "))
n = int(input("n = "))

with open(IN_FILE, "w", encoding="utf-8") as f:
    f.write(f"{m} {n}\n")
    for _ in range(m):
        row = [randint(-5, 5) for _ in range(n)]
        f.write(" ".join(str(v) for v in row) + "\n")

print(f"Создан: {IN_FILE}")

with open(IN_FILE, "r", encoding="utf-8") as f:
    m2, n2 = map(int, f.readline().split())
    a = []
    for _ in range(m2):
        a.append([int(x) for x in f.readline().split()])

count = sum(1 for row in a if all(v != 0 for v in row))

flat = [v for row in a for v in row]
cnt = Counter(flat)
repeated = [v for v, c in cnt.items() if c > 1]

with open(OUT_FILE, "w", encoding="utf-8") as fo:
    fo.write("Матрица:\n")
    for row in a:
        fo.write(" ".join(f"{v:4d}" for v in row) + "\n")
    fo.write(f"\nКоличество строк без нулевых элементов: {count}\n")
    if not repeated:
        fo.write("Нет повторяющихся чисел\n")
    else:
        fo.write(f"Максимальное из повторяющихся: {max(repeated)}\n")

print(f"Результат: {OUT_FILE}")
    