def series(x, eps):
    if not (-3 < x < 1):
        return None, 0
    term = 0.5
    s = term
    n = 0
    while abs(term) > eps:
        n += 1
        term *= -(x + 1) / 2
        s += term
    return s, n + 1

xb = float(input("Xbeg = "))
xe = float(input("Xend = "))
dx = float(input("Dx = "))
eps = float(input("Eps = "))

print("+----------+----------+----+")
print("|    X     |    Y     | N  |")
print("+----------+----------+----+")

x = xb
while x <= xe + 1e-12:
    y, n = series(x, eps)
    if y is None:
        print(f"| {x:8.2f} |  недоп.  | -- |")
    else:
        print(f"| {x:8.2f} | {y:8.5f} | {n:2d} |")
    x += dx

print("+----------+----------+----+")
