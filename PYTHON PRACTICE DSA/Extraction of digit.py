# n= 5876 ( extraction of digits)

num=5876
while num>0 :
    last_digit=num % 10
    print(last_digit)
    num= num // 10
