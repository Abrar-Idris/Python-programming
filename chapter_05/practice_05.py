# search for a number x in this tuple uing loop

# collection = (1,4,16,25,36,49,64,81,100)

# x = int(input("enter the x :"))

# i = 0
# while i <len(collection):
#     if x == collection[i]:
#         print("x found at index :",i)
#         break
#     i+=1
# else:
#     print("number not found")

i =1
while i<=10:
    if(i%2 !=0):
        i+=1
        continue
    print(i)
    i +=1