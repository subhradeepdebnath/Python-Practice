n = 20
num = n
factors = []

for i in range(1, num // 2 + 1):
    if num % i == 0:
        factors.append(i)

factors.append(num)
print(factors)
