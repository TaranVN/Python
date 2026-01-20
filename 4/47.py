n = int(input())
nfactorial = 1
s = 0

for i in range(1, n + 1):
    nfactorial *= i
    s += nfactorial

print(s)