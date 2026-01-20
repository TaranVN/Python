N = int(input())
K = int(input())

a, b = 0, 1
sum = 0
count = 0

for i in range(1, K + N):
    a, b = b, a + b
    if i >= K:
        sum += a
        count += 1
    if count == N:
        break

print(sum)