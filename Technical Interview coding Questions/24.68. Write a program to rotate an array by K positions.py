def func(arr,k):
    n=len(arr)
    k=k%n
    a=[]
    for i in range(k,n):
        a.append(arr[i])
    for j in range(0,k):
        a.append(arr[j])
    print(*a)
arr=list(map(int, input().split()))
k=int(input())
func(arr,k)