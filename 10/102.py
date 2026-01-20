input_file = "Таран_Ум252_ввод2.txt"
output_file = "Таран_Ум252_вывод2.txt"

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

n = int(lines[0].strip())
matrix = []

for i in range(1, n + 1):
    row = list(map(int, lines[i].split()))
    matrix.append(row)

new_matrix = []
for row in matrix:
    new_row = row.copy()
    min_index = row.index(min(row))
    if new_row[min_index] % 2 == 0:
        new_row[min_index] = 0
    else:
        new_row[min_index] = 1
    new_matrix.append(new_row)

with open(output_file, "w", encoding="utf-8") as f:
    f.write("Новая матрица:\n")
    for row in new_matrix:
        f.write(" ".join(map(str, row)) + "\n")