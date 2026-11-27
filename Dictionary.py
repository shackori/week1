# dictionaries are used to store data values in key:value pairs


student = {
    "name": "Anders",
    "age": 14,
    "grade": "A",
    "Height": 5.9,
    "marks": [76, 89, 90, 95, 100]
}
print(student)
print(student["name"])  # prints the value associated with the key "name"


student["marks"] = 80  # updates the value associated with the key "marks"
print(student["marks"])  # prints the updated value associated with the key "marks"









student["gender"] = "Male"  # adds a new key-value pair to the dictionary
print(student)  # prints the updated dictionary with the new key-value pair



print(student["gender"])