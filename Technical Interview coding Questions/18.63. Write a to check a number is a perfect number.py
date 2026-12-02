def func(n):
    a=[]
    sum=0
    for i in range(1,n):
        if n%i==0:
            a.append(i)
    for i in range(len(a)):
        sum+=a[i]
    if sum==n:
        print("perfect number")
    else:
        print("not a perfect number")       
n=int(input())
func(n)