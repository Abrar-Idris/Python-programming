# STRING FUNCTIONS
"""
1.str.endwith("er") // returns true if string ends with substr
2.str.capitalize() // capitalizes 1st char
3.str.replaced(old,new) //replaces all occurrences of old with new
4.str.find(word) //returns first index of first occurrence
5.str.count("am") //counts the occureence of substr in string
"""

# str1 = 'i am studing python from apnacollege'

# print(str1.endswith("ge")) # ge par yah  string end hote hai ki nahi?

#capitalize fucntion------------------

# print(str1.capitalize()) # create new string not modefiy old string

# if we want to change old string write like this
# str1 = 'i am studing python from apnacollege'

# str1 = str1.capitalize()
# print(str1.capitalize())

# REPLACE FUNCTION-------------------------
# str1 = 'i am studing python from apnacollege'
# # print(str1.replace("o", "A"))
# print(str1.replace("python", "java"))

# FIND FUNCTION-----------------
# check karo ki yah word exit karte hai ki nahi karte hai ..
# str1 = 'i am studing python from apnacollege'
# print(str1.find("q")) 


# COUNT FUNCTION---------
# count number of repeat word
str1 = 'i am studing python from apnacollege'
print(str1.count("i"))
print(str1.count("python"))











