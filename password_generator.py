import random 
import string 

print("Password Generator")

#Ask user for password length 
length = int(input("Enter the desired password length: "))

#Characters to choose from 
lower = string.ascii_lowercase 
upper = string.ascii_uppercase 
numbers = string.digits
symbols = string.punctuation

#Combine all characters 
all_chars = lower + upper + numbers + symbols 

#Generate password 
password = "".join(random.choice(all_chars) for _ in range(length))

print("Your generated password is:", password)