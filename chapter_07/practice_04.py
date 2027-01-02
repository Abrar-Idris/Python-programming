# WAF to find in which line of the file does word 
# "learning" occur first print -1 if word not found

word = "learning"
data = True
line_no = 1

with open("practice.txt", 'r') as f:
    while data:
        data = f.readline()

        if word in data:
            print("Word found at line:", line_no)
            break

        line_no += 1