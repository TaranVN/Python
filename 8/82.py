import random

n = int(input("Введите количество строк матрицы: "))
m = int(input("Введите количество столбцов матрицы: "))

matrix = [[random.randint(1, 500) for _ in range(m)] for _ in range(n)]

print("Исходная матрица:")
for row in matrix:
    print(row)

new_matrix = []

for row in matrix:
    new_row = row.copy()
    min_index = row.index(min(row))
    if int(row[min_index]) % 2 == 0: 
        new_row[min_index] = 0
    else:
        new_row[min_index] = 1
    new_matrix.append(new_row)

print("\nНовая матрица:")
for row in new_matrix:
    print(row)