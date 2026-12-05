def func(arr):
    large=arr[0]
    for i in range(len(arr)):
        if arr[i]>large:
            large=arr[i]
    small=arr[0]
    for j in range(len(arr)):
        if arr[j]<small:
            small=arr[j]
    print("largest:",large)
    print("smallest:",small)
arr=list(map(int, input().split()))
func(arr)