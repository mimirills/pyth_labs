from math import sqrt

def f(x):
    if x < -3:
        return 2.0
    elif x < 0:
        return -x / 3
    elif x < 3:
        return -2.0
    else:
        return x - 4

x = float(input("x = "))
print(f"X={x:.2f} Y={f(x):.2f}")
