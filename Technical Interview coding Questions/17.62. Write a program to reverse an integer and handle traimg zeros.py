def func(n):
    m=[]
    x=str(n)
    for i in range(len(x)-1,-1,-1):
            m.append(x[i])
    print(int("".join(m)))
n=int(input())
func(n)