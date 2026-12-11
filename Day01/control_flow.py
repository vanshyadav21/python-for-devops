#Now we are learnig Conditional Statement

env = input ("Enter user Environment:")
print("User Environment is :",env)
if env == "prd":
    print("Don't deploy on friday")
elif env == "stg":
    print("Take Backup & Test Well")
else:
    print("deploy on any day")







# this python script for taking input from user 
#when we take input from user the input will be str by default
#we ned to fix using Type Casting

#a = int(input("Enter the frist num : "))
#b = int(input("Enter the second num : "))

#print (" This is a multiplication of 1 & 2 :", a*b)