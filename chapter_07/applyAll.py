# starting text par override karne ka hai ...
# r+ use karo..

# f = open("demo.txt","r+")

# # f.write("abc")
# print(f.read())
# f.close()

# file on trancate mode all file 
# data are delete and file is emepty show
f = open("demo.txt","w+")

print(f.read())
# print black but
f.write("abc")
# in file abc is print
f.close()


# append data 
f = open("demo.txt","w+")

print(f.read())
# print black but
f.write("abc")
# in file abc is print
f.close()


