# couunt how many times the m numbers come form the n numbers,. here we use the brute force method.
n=[5,9,3,5,9,2,1,4,4,6,3]
m=[77,2,6,7,1,9]
for num in m:
    count=0
    for x in n:
        if (x==num):
            count+=1
    print(count)
 

 