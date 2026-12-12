
nums = [5, 9, 3, 5, 9, 2, 1, 4, 4, 6, 3]

def func(nums, left, right):
    if left >= right:
        return
    nums[left], nums[right] = nums[right], nums[left]
    func(nums, left + 1, right - 1)  

func(nums, 0, len(nums) - 1)

print(nums)
