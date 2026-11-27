# Integer, numbers
# Float, Numbers with decimal points
# String ,Texts
# Boolean, True or false

name = "John"

age = 15

float_number = 3.14

is_child = True

is_adult = False

print(f"My name is {name}. I am {age} years old. My favourite number is {float_number}. Is it true that I am a child? {is_child}. Is it true that I am an adult? {is_adult}.")
print(type(age))

# == equal to















age = int(input("What is your age? "))


if age < 11:
        print("You are a child.")
elif age >= 12 and age <= 18:
        print("You are a teenager.")
elif age >= 55:
        print("You are a senior citizen.")