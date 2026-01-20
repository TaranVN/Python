import random

arr = [random.randint(-10, 10) for _ in range(10)]
print(arr)

for i in range(9):
    if arr[i] < 0 and arr[i + 1] < 0:
        print(arr[i], arr[i + 1])