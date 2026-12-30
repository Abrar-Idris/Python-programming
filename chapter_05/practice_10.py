# WAP to find the factorial of first n numbers.(using for)

n = int(input("enter N :"))
factorial =1
i =1
while i<=n:
    factorial*= i
    i += 1   
print("sum of n :",factorial)

