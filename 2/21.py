import math

x = float(input("Введите x: "))
y = float(input("Введите y: "))
z = float(input("Введите z: "))

s = math.log(y ** (-math.sqrt(abs(x)))) * (x - y / 2) + math.sin(math.atan(z)) ** 2

print(f"{s:.2f}")