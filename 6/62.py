import random

arr = [random.randint(-10, 10) for _ in range(10)]
print(arr)

new_arr = []

for x in arr:
    if x not in new_arr:
        new_arr.append(x)

print(new_arr)