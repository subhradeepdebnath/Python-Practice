# Search for number X in this tuple (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

nums=(1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x=36
idx=0
for val in nums:
    if(val == x):
        print("index found at", idx)
    idx+=1