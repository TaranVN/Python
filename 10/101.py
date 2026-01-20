input_file = "Таран_Ум252_ввод1.txt"
output_file = "Таран_Ум252_вывод1.txt"

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

n = int(lines[0].strip()) 
matrix = []

for i in range(1, n + 1):
    row = list(map(int, lines[i].split()))
    matrix.append(row)

for row in matrix:
    row.sort()

with open(output_file, "w", encoding="utf-8") as f:
    f.write("Матрица после сортировки строк:\n")
    for row in matrix:
        f.write(" ".join(map(str, row)) + "\n")