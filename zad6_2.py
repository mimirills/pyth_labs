from random import uniform

IN_FILE  = "lab6_v12_lab4_in.txt"
OUT_FILE = "lab6_v12_lab4_out.txt"

n = int(input("N = "))
A = float(input("A = "))
B = float(input("B = "))

a = [uniform(-10, 10) for _ in range(n)]

with open(IN_FILE, "w", encoding="utf-8") as f:
    f.write(f"{n}\n")
    f.write(f"{A} {B}\n")
    f.write(" ".join(f"{v:.4f}" for v in a) + "\n")

print(f"Создан: {IN_FILE}")

with open(IN_FILE, "r", encoding="utf-8") as f:
    n = int(f.readline())
    A, B = map(float, f.readline().split())
    a = [float(x) for x in f.readline().split()]

idx = max(range(n), key=lambda i: abs(a[i])) + 1

first_pos = None
for i, v in enumerate(a):
    if v > 0:
        first_pos = i
        break

if first_pos is None:
    s = 0.0
else:
    s = sum(a[first_pos + 1:])

left = [v for v in a if A <= int(v) <= B]
right = [v for v in a if not (A <= int(v) <= B)]
a2 = left + right

with open(OUT_FILE, "w", encoding="utf-8") as fo:
    fo.write("Исходный массив:\n")
    fo.write(" ".join(f"{v:8.3f}" for v in a) + "\n")
    fo.write(f"\nНомер максимального по модулю: {idx}\n")
    fo.write(f"Сумма после первого положительного: {s:.4f}\n")
    fo.write("\nМассив после преобразования:\n")
    fo.write(" ".join(f"{v:8.3f}" for v in a2) + "\n")

print(f"Результат: {OUT_FILE}")
