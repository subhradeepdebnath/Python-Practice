# you are given a number of array of numbers,and you have a target value , if the sum of any two numbers become the target value, then return that two index.
nums=(5,4,3,8,2,7)
target=12
n=len(nums)
for i in range (0, n-1):
    for j in range(i+1,n):
        if nums[i]+nums[j]==target:
            print(i,j)