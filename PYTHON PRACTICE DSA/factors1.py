n=20
num=n
factors=[]
for i in range(1,n+1):
    if num% i==0:
        factors.append(i)
print(factors)


