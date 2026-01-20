def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def subtract_fractions(A, B, C, D):
    num = A * D - C * B
    den = B * D
    g = gcd(abs(num), den)
    return num // g, den // g

A = int(input("Введите числитель первой дроби: "))
B = int(input("Введите знаменатель первой дроби: "))
C = int(input("Введите числитель второй дроби: "))
D = int(input("Введите знаменатель второй дроби: "))

num, den = subtract_fractions(A, B, C, D)
print("Ответ: "f"{num}/{den}")