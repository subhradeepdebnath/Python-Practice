# find the maximum subarray sum?

nums=[-2,3,4,-6,7]
n=len(nums)
maxi=float("-inf")
for i in range(0,n):
    total=0
    for j in range(i,n):
        total=total+ nums[j]
        maxi=max(maxi, total)
    print(maxi)