# Day 2 of quizes
name = input("Enter your name: ")
birth_year = int(input("Enter your birth year: "))
current_year = 2026

age = current_year - birth_year
if age < 11:
        print("You are a child.")
elif age >= 12 and age < 18:
        print("You are a teenager.")        
elif age < 55:
        print("You are an adult.")
else:
        print("You are a senior citizen.")        