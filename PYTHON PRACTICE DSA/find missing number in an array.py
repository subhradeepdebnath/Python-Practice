#find missing number in an array?
nums = [0, 1, 2, 3, 5, 6, 7, 8, 9]
n= len (nums)
for i in range(0,n+1):
    if i not in nums:
        print(i)