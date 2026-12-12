
n = [5, 9, 3, 5, 9, 2, 1, 4, 4, 6, 3]
m = [77, 2, 6, 7, 1, 9]

hash_list = [0] * 100

for num in n:
    hash_list[num] += 1

for num in m:
    print(hash_list[num])
