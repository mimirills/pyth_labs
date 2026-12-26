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

idx = max(range(n), key=lambda i: abs(a[i])) + 1
print(f"\nНомер максимального по модулю: {idx}")

a2 = transform(a, A, B)
print("\nМассив после преобразования:")
print(*[f"{v:8.3f}" for v in a2])
