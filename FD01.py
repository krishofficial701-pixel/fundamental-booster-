print("Welcome to the Interactive Personal Data Collector!")
print("\n")
N=input("Please enter your name:")
A=int(input("Please enter your age:"))
H=float(input("Please enter your height in meters:"))
F=int(input("Please enter your favourite number"))

print("Thanks you! Here is the information we collected:")


print(f"Name:{N},Type:{type(N)}Memory address:{id(N)}")
print(f"Age: {A},Type:{type(A)}Memory address:{id(A)}")
print(f"Height: {H},Type:{type(H)}Memory address:{id(H)}")
print(f"Favourite Number: {F},Type:{type(F)}Memory address:{id(F)}")


import datetime
year=datetime.datetime.now().year
print("Your birth year is approximatly:",year-A,"(based on your age of 18)")

print("Thank you for using the  Personal Data Collector. Goodbye!")



