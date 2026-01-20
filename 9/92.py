def find_max():
    x = int(input())
    if x == 0:
        return 0
    else:
        m = find_max()
        return max(x, m)

print(find_max())