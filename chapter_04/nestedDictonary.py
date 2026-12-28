# nested dictionary
student = {
    "name": "abrar",
    "subject":{
        "phy":97,
        "maths":89,
        "chem":80,
    }
}
# print(student)
# call nested data
print(student["subject"]["chem"])

# get all keys
print(student.keys())
