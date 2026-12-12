# WAP to enter the mark of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary and add one by one.use subject name as key & mark as value?

marks={}

x= int(input("enter marks of physics: "))
marks.update({"physics": x})

x= int(input("enter marks of math: "))
marks.update({"math": x})

x= int(input("enter marks of chem: "))
marks.update({"chem": x})

print(marks)