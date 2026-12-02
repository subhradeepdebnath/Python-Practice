def func(arr):
    l=arr[0]
    s=None
    for i in range(len(arr)):
        if arr[i]>l:
            l=arr[i]
    for j in range(len(arr)):
            if arr[j]<l:
                if s is None or arr[j]> s:
                    s=arr[j]
    
    if s is None:
        print("No second largest element")
    else:
        print(s)

arr=list(map(int, input().split()))
func(arr)