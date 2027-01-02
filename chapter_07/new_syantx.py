# new pay to apply file operation 

with open("demo.txt",'r') as f:
    data = f.read()
    print(data)
# no need to compalsury close file wirtten

with open("demo.txt","w") as f:
    f.write("my name is abrar")
