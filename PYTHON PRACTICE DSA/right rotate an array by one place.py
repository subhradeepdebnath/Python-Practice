#Right rotate an array by one place?

nums=[32,54,3,62,6,777,3,333]
n=len(nums)
temp=nums[n-1]
for i in range(n-2,-1,-1):
    nums[i+1]=nums[i]
nums[0]=temp
print(nums)