from random import uniform

R = float(input("R = "))

def inside(x, y):
    return (x <= 0) and (y >= 0) and (x*x + y*y <= R*R)

print("   X        Y      Result")
for _ in range(10):
    x = uniform(-R, R)
    y = uniform(-R, R)
    print(f"{x:7.2f}  {y:7.2f}   {'Yes' if inside(x, y) else 'No'}")
