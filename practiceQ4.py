# Q1.WAP to check if a number entered by the user i odd or even

# num = int(input("enter the number :"))

# if(num%2==0):
#     print("number is even")
# else:
#     print("number is odd")

# Q2. WAP to check if a number is a multiply of 7 or not

# num = int(input("enter the number :"))

# if(num%7==0):
#     print("this number is multiply by 7")
# else:
#     print("not multiply")
    
    
# find the greatest of 3 number entered by the user

num1 = int(input("enter the number1 :"))
num2 = int(input("enter the number2 :"))
num3 = int(input("enter the number3 :")) 

if(num1>num2 and num1>num3):
    print("first greater :",num1)
elif(num2>num3):
    print("Second is greater : ",num2)
else:
    print("third is largest : ",num3)