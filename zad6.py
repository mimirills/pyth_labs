from math import sin, cos, tan

IN_FILE  = "lab6_v12_lab1_in.txt"
OUT_FILE = "lab6_v12_lab1_out.txt"

def z1(a):
    return (sin(4*a) / (1 + cos(4*a))) * (cos(2*a) / (1 + cos(2*a)))

def z2(a):
    return tan(a)

with open(IN_FILE, "w", encoding="utf-8") as f:
    f.write("# alpha\n")
    for v in [-1.0, 0.0, 0.5, 1.0, 2.0, 3.0]:
        f.write(f"{v}\n")

print(f"Создан: {IN_FILE}")

with open(IN_FILE, "r", encoding="utf-8") as fi, \
     open(OUT_FILE, "w", encoding="utf-8") as fo:

    fo.write("+----------+----------+----------+\n")
    fo.write("|  alpha   |    z1    |    z2    |\n")
    fo.write("+----------+----------+----------+\n")

    for line in fi:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        a = float(line.split()[0])
        try:
            y1 = z1(a)
        except ZeroDivisionError:
            y1 = float("nan")
        try:
            y2 = z2(a)
        except ZeroDivisionError:
            y2 = float("nan")
        fo.write(f"| {a:8.4f} | {y1:8.5f} | {y2:8.5f} |\n")

    fo.write("+----------+----------+----------+\n")

print(f"Результат: {OUT_FILE}")
