from random import uniform

def transform(a, A, B):
    left = [v for v in a if A <= int(v) <= B]
    right = [v for v in a if not (A <= int(v) <= B)]
    return left + right

n = int(input("N = "))
A = float(input("A = "))
B = float(input("B = "))

a = [uniform(-10, 10) for _ in range(n)]
print("Исходный массив:")
print(*[f"{v:8.3f}" for v in a])

first_pos = None
for i, v in enumerate(a):
    if v > 0:
        first_pos = i
        break

if first_pos is None:
    print("\nПоложительных элементов нет, сумма = 0")
else:
    s = sum(a[first_pos + 1:])
    print(f"\nСумма после первого положительного (индекс {first_pos}): {s:.4f}")

a2 = transform(a, A, B)
print("\nМассив после преобразования:")
print(*[f"{v:8.3f}" for v in a2])
