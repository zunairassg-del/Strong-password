import random
import string

password = input("Enter your password: ")

desired_length = int(input("Enter desired length of secret code: "))


secret_code = ""

for char in password:
    if char.isalnum():  
        secret_code += chr(ord(char) + 2)
    else:  
        secret_code += random.choice(string.punctuation)

while len(secret_code) < desired_length:
    secret_code += random.choice(string.ascii_letters + string.digits + "_!@#$%^&*")

secret_code = secret_code[:desired_length]

print("Secret code:", secret_code)