n = "soilsnknenflsknlaalnslnalnlnfkiwa"
m = ["a", "w", "s", "l"]

hash_list = [0] * 26   # to count frequency

for ch in n:
    ascii_value = ord(ch)
    index = ascii_value - 97
    hash_list[index] += 1

for ch in m:
    ascii_value = ord(ch)
    index = ascii_value - 97
    print(ch, "=", hash_list[index])
