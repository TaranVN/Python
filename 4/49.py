N = int(input())

a, b = 0, 1
sum = 0

for _ in range(N):
    sum += b
    a, b = b, a + b

print(sum)