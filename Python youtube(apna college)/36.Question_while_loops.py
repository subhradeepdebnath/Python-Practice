# Search for a number x in this tuple using loop>[ 1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

nums=( 1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
x= int(input("Enter the valu you want to found: "))
n=0
while n < len(nums):
    if nums[n] == x:
            print("foun at index", n)
    n += 1