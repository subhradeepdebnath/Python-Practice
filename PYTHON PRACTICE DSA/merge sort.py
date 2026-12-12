n = [1,8,1,21,3,8,4,3,2,8,1,6]

def merge_array(left, right):
    result = []
    i, j = 0, 0
    n, m = len(left), len(right)

    # main merging loop
    while i < n and j < m:
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # leftover elements in left
    while i < n:
        result.append(left[i])
        i += 1

    # leftover elements in right
    while j < m:
        result.append(right[j])
        j += 1

    return result


print(merge_array([1,3,5], [2,4,6]))