#This script for loop and while loop
name= input("Enter username:")
while name != "vansh":
    print("you're not authorised user,Try again")
    name= input("Enter username:")
print("username is :",name)
num = int(input("Enter any number you want table for :"))
print(f"user input:, {num}")
    
for i in range(1,11):
    print(f" {num} x {i} = {num * i}")


