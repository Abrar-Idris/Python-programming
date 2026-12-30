# search for a number x in this tuple using loop

collection = (1,4,16,25,36,49,64,81,100)

x =36

index =0
for val in collection:
    if(val == x):
        print("found x index :",index)
        break
    index+=1
else:
        print("not found")