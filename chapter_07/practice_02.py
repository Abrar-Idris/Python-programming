# WAF that replace all occurrences of "java" wiht pyhton in above file

with open("practice.txt",'r') as f:
    # read data first
    data = f.read()
    # replace data in file 
new_data =data.replace("java","python")
print(new_data)

# overide new data using 'w' 
with open("practice.txt",'w') as f:
    f.write(new_data)

    
