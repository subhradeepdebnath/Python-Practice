def func(arr):
    n=len(arr)+1
    a=[]
    for i in range(1,n):
        if i not in arr:
            a.append(i) 
    print(a)
arr=list(map(int, input().split()))
func(arr)