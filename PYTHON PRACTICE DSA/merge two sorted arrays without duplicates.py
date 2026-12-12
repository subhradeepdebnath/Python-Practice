nums1 = [2,1,6,3,7,22,8,11,3,4]
nums2 = [4,2,1,6,55,8,22,47,556,23]

nums1.sort()
nums2.sort()

result = []
n = len(nums1)
m = len(nums2)
i = 0
j = 0

while i < n and j < m:
    if nums1[i] <= nums2[j]:
        if len(result) == 0 or result[-1] != nums1[i]:
            result.append(nums1[i])
        i += 1
    else:
        if len(result) == 0 or result[-1] != nums2[j]:
            result.append(nums2[j])
        j += 1

while i < n:
    if len(result) == 0 or result[-1] != nums1[i]:
        result.append(nums1[i])
    i += 1

while j < m:
    if len(result) == 0 or result[-1] != nums2[j]:
        result.append(nums2[j])
    j += 1

print(result)
