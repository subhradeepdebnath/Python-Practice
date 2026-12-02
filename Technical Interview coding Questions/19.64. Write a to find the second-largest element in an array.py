def func(arr):
    l=arr[0]
    s=arr[1]
    for i in range(len(arr)):
        if arr[i]>l:
            l=arr[i]
    for j in range(len(arr)):
            if arr[j]>s and arr[j]<l :
                s=arr[j]
    print(s)
arr=list(map(int, input().split()))
func(arr)