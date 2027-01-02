# search if the word "learing" exists in the file or not
def check_for_word():
    word = "abrar"
    with open("practice.txt",'r') as f:
     data = f.read()
    # using if condition if word exist are not 
    if(data.find(word) != -1):
        print("found")
    else:
        print("not found")

# call function
check_for_word()
