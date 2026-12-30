# WAP to find the sum of first n nuumbers.(using while)

# n = int(input("enter N :"))
# sum = 0
# i =1
# while i<=n:
#     sum += i
#     i += 1   
# print("sum of n :",sum)


n = int(input("enter N :"))
sum = 0
for i in range(1,n+1):
    sum += i 
print("sum of n :",sum)
        