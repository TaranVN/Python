n = int(input("Введите двузначное число: "))

n = abs(n)
a = n // 10
b = n % 10

if 10 <= n <= 99:
    if a == b:
        print("Да")
    else:
        print("Нет")
else:
    print("Введенное число не двузначное")