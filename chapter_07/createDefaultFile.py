# create default file 
# if file not exist and we use "w" write method 
# python will create file auto 
# example 

# f = open("sample.txt","w")

# data =f.read()
# print(data)
# f.close()

f = open("sample.txt","r")

data = f.read()
print(data)

f.close()