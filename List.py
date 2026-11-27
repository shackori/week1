# Lists = used to store multiple items in a single variable
# Lists are one of 4 built-in data types in Python used to store collections of data
marks =[76, 89, 90, 95, 100]
#print(marks[3])
marks.append(85)  # adds 85 to the end of the list
#print(marks)
marks.remove(89)  # removes 89 from the list
#print(marks)
marks.insert(2, 88)  # inserts 88 at index 2



for mark in marks:
    print(marks)
