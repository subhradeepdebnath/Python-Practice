#check if the array is sorted or not?
nums=[1,2,5,34,111]
n=len(nums)
for i in range(n-1):
    if nums[i]>nums[i+1]:
        print("Array is not sorted")
        break
else:
    print("Array is sorted")