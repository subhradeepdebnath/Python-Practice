# WAP to find the greatest of three numbers entered by the users?
num1=int(input("enter your 1st num: "))
num2=int(input("enter your 2nd num: "))
num3=int(input("enter your 3rd num: "))
if(num1>num2 and num1>num3):
    print(num1)
elif(num2>num3):
    print(num1)
else:
    print(num3)