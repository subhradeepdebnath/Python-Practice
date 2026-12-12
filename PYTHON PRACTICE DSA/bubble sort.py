nums= [1,5,4,8,9,3,7]
n=len(nums)
for i in range (n-2,-1,-1):
    for j in range (0, i+1):
        if nums[j]> nums[j+1]:
            nums[j], nums[j+1]= nums[j+1], nums[j]
print(nums)