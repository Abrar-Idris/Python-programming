# keys() method // returns all keys
# values() method // returns all values
# items() method // returns all (key,val) pairs as tuples
# get("key") method // returns the key according to value
# update(newDict) method //inserts the specifid items to the dictionary

students = {
    "student1": {
        "name": "Abrar",
        "age": 21,
        "city": "Mumbai"
    },

    "student2": {
        "name": "Rahul",
        "age": 22,
        "city": "Pune"
    },

    "student3": {
        "name": "Amit",
        "age": 20,
        "city": "Delhi"
    }
}

# print all keys
# print(students.keys())

# type casting
# print(list(students.keys()))

# length of dectionary
# print(len(students)) 

# find list length
# print(len(list(students.keys())))

# print all values
# print(list(students.values()))

#items method give all paires
# print(students.items())

# access particular pairs
# pairs = list(students.items())
# print(pairs[1])

# i want to print student name
# print(students["student1"])

# use this way to access value just becuse they will not give error
print(students.get("student4")) #none

#update method
new_dict = {"class":11,"block":"B"}
students.update(new_dict)
print(students)
