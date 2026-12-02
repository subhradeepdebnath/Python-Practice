def func(n):
    m=str(n)
    sum=0
    for i in range(len(m)):
        sum+=int(m[i])
    print(sum)
n=int(input())
func(n)