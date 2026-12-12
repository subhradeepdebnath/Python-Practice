#implementing linear search
nums = [5, 12, 7, 0, 9, 3, 18, 0, 25, 4]
n=len(nums)
for i in range(0,n):
    if(nums[i]==3):
        print(i)
        break
else:
    print("Not present")
        