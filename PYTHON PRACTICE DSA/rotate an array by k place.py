#Right rotate an array by k place?

nums=[32,54,3,62,6,777,3,333]
n=len(nums)
k=n%5
nums[:]=nums[n-k: ]+ nums[ :n-k]
print(nums)