# WAP to check if a list contains a palindrome of elements. (hints: use copy() method)?

list1= [2, 4, 5, 4, 2]
list2=[2,5,3,4]

list=list1.copy()
list.reverse()
if(list==list1):
    print("palindrome")
else:
    print("non-palindrome")

list=list2.copy()
list.reverse()
if(list==list2):
    print("palindrome")
else:
    print("non-palindrome")