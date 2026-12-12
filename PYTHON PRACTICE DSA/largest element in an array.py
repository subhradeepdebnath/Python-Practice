# find the largest number in an array?
nums = [55,52,896,12,3,0,5,4,7,111,452]

largest = nums[0]
n= len(nums)
for i in range(0,n):
    largest=max(largest,nums[i])
print(largest)