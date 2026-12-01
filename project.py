print("Welcome to the Intreactive Personal Data Collector!\n")

name=input("please enter your name:").strip('')
height=float(input("please enter your height in meters:"))
fevourite_number=int(input("please enter your fevourite number:"))
age=int(input("Please enter your age:"))

print("\nThank you! Here is the information we collected:\n")
print(f"name:{name}(type:{type(age)},Memory Address:{id(age)})")
print("\nAge:", age)
print("Type:", type(age))
print("Memory Address:", id(age))

print("\nHeight:", height)
print("Type:", type(height))
print("Memory Address:", id(height))
fevourite_number = int(input("Please enter your favourite number:"))

print("\nFavourite Number:", fevourite_number)
print("Type:", type(fevourite_number))
print("Memory Address:", id(fevourite_number))
"""print("\nfevourite_number:",Favourite_number)
print("Type:", type(favourite_number))
print("Memory Address:", id(favourite_number))"""

#Calculating approximate birth year
from datetime import datetime

age = int(input("Please enter your age:"))

current_year = datetime.now().year
birth_year = current_year - age
print("Your birth year is approximately:", birth_year)


print("\nThank you for using the Personal Data Collector. Goodbye!")
