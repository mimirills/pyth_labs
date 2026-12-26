from math import sin, cos, tan

alpha = float(input("Введите alpha (в радианах): "))

if abs(1 + cos(4 * alpha)) < 1e-10 or abs(1 + cos(2 * alpha)) < 1e-10:
    print("Ошибка: знаменатель равен нулю")
else:
    z1 = (sin(4 * alpha) / (1 + cos(4 * alpha))) * (cos(2 * alpha) / (1 + cos(2 * alpha)))
    z2 = tan(alpha)
    print(f"z1 = {z1:.4f}")
    print(f"z2 = {z2:.4f}")
