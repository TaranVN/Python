N = int(input("Введите количество чисел: "))
sum = 0

print("Введите значения: ")
for _ in range(N):
    sum += int(input())

print(sum)