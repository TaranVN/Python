def print_digits_reverse(n):
    print(n % 10) 
    if n // 10 != 0:
        print_digits_reverse(n // 10)

N = int(input("Введите натуральное число N: "))
print_digits_reverse(N)