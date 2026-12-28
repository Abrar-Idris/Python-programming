# question: figure out a way to store 9 and 9.0 as
# separate values in the set.(you can take help of built-in data types)

# one posible solution
number = {9,"9.0",8,"8.0"}
print(number)

# second posssible solution 
number = {("int",9),('float',9.0),8,}
print(number)



