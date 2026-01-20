import random

n = int(input("Введите количество строк матрицы: "))
m = int(input("Введите количество столбцов матрицы: "))

matrix = [[random.randint(0, 20) for _ in range(m)] for _ in range(n)]

print("Исходная матрица:")
for row in matrix:
    print(row)

for row in matrix:
    row.sort()

print("\nМатрица после сортировки строк:")
for row in matrix:
    print(row)