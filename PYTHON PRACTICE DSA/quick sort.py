nums = [4,1,5,3,7,9,8]

def partition(nums, low, high):
    pivot = nums[low]
    i = low
    j = high

    while i < j:
        while nums[i] <= pivot and i <= high - 1:
            i += 1
        while nums[j] > pivot and j >= low + 1:
            j -= 1
        if i < j:
            nums[i], nums[j] = nums[j], nums[i]

    nums[low], nums[j] = nums[j], nums[low]  # place pivot correctly
    return j   # return pivot index

# ✅ Call the function
pivot_index = partition(nums, 0, len(nums) - 1)

# ✅ Print results
print("Pivot index:", pivot_index)
print("Array after partition:", nums)
