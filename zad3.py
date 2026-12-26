def f(x):
    if x < -3:
        return 2.0
    elif x < 0:
        return -x / 3
    elif x < 3:
        return -2.0
    else:
        return x - 4

xb = float(input("Xbeg = "))
xe = float(input("Xend = "))
dx = float(input("Dx = "))

print("+----------+----------+")
print("|    X     |    Y     |")
print("+----------+----------+")

x = xb
while x <= xe + 1e-12:
    print(f"| {x:8.2f} | {f(x):8.2f} |")
    x += dx

print("+----------+----------+")
