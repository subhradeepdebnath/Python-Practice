#move zero to the end of the list?
nums = [4, 0, 7, 12, 0, 9, 15, 0, 3, 8]
n=len(nums)
temp=[]
for i in range(0,n):
    if(nums[i]!=0):
        temp.append(nums[i])
m=len(temp)
for i in range(0,m):
    nums[i]=temp[i]
for i in range(m,n):
    nums[i]=0
print(nums)