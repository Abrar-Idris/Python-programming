# question: WAP to enter marks of 3 subject from the user and store
# them in a dictipnary.start with an empty dictionary and add one by one 
# use subject name as key and marks as value,

marks = {}
x = int(input("enter phy marks :"))
marks.update({"phy":x})
x2 = int(input("enter chem marks :"))
marks.update({"phem":x2})
x3 = int(input("enter maths marks :"))
marks.update({"maths":x3})

print(marks)
