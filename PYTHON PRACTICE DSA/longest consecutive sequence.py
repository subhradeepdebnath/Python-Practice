nums=[100,6,66,8,8,96,16,22,9,11,10,25,14]
my_set=set(nums)
longest=0
for num in my_set:
    if num-1 not in my_set:
        x=num
        count=1
        while x+1 in my_set:
            x+=1
            count+=1
        longest=max(longest,count)

print(longest)
