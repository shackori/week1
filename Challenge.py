student = {
    "name": "Anders",
    "age": 14,
    "marks": [76, 89, 90, 95, 100]
}

def calculate_average(marks):
    return sum(marks) / len(marks)

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

average = calculate_average(student["marks"])
grade = calculate_grade(average)

print("Average:", average)
print("Grade:", grade)