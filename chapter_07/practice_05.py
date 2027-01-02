# from a file containing numbers separated by comma,
# print the count of even numbers

count = 0
with open("count.txt",'r') as f:
    data = f.read()
    print(data)
    # for i in range(len(data)):
    #     if(data[i]== ","):
    #         print(int(count))
    #         count = ""
    #     else:
    #         count += data[i]
    nums = data.split(",")
    # print(nums)
    for val in nums:
        if(int(val)%2==0):
            count +=1
print("total even number is :",count)           