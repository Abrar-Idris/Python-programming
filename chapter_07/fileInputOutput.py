# python can be used to perform operation on a file(read and write)
# type of all files
# 1.text files: txt,docx,log etc
# 2.binary files.: mp4,mov,png,jpeg etc

f = open("demo.txt","r")

# read() entire file
# read(5) five charateres
# readline() read one line at a time

data = f.read()
print(data)


line1 = f.readline()
print(line1)
# print(type(line1))

line2 = f.readline()
print(line2)

line3 = f.readline()
print(line3)
f.close()


