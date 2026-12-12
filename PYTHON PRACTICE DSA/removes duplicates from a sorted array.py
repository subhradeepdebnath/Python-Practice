# Remove the duplicate from the array ,and print how many total unique numbers are there?
nums=[1,1,2,4,6,6,8,8,8,50,200,200]
n=len(nums)
my_dict={}
for i in nums:
    my_dict[i]=0
j=0
for k in my_dict:
    nums[j]=k
    j+=1
print("total unique numbers are :",j)
print("the unique numbers are: ",nums[:j])