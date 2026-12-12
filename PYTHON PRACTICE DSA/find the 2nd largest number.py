#Find the 2nd largest number in the array?
nums = [55,52,896,12,3,0,5,4,7,111,452]
largest=float("-inf")
s_largest=float("-inf")
n=len(nums)
for i in range(n):
    largest=max(largest,nums[i])
for i in range(n):
    if nums[i]>s_largest and nums[i]!=largest:
        s_largest=nums[i]
print(s_largest)