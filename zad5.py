from random import randint
from collections import Counter

m = int(input("m = "))
n = int(input("n = "))

a = [[randint(-5, 5) for _ in range(n)] for _ in range(m)]

print("Матрица:")
for row in a:
    print(" ".join(f"{v:4d}" for v in row))

count = sum(1 for row in a if all(v != 0 for v in row))
print(f"\nКоличество строк без нулевых элементов: {count}")

flat = [v for row in a for v in row]
cnt = Counter(flat)
repeated = [v for v, c in cnt.items() if c > 1]

if not repeated:
    print("Нет чисел, встречающихся более одного раза")
else:
    print(f"Максимальное из повторяющихся чисел: {max(repeated)}")
