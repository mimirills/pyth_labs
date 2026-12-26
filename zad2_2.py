R = float(input("R = "))
x = float(input("x = "))
y = float(input("y = "))

def inside(x, y):
    return (x <= 0) and (y >= 0) and (x*x + y*y <= R*R)

print("Попадает" if inside(x, y) else "Не попадает")
