import random
import string

length = int(input("Enter password length: "))

let = string.ascii_letters
num = string.digits
sym = string.punctuation

all_chars = let + num + sym

password = ""
for i in range(length):
    password += random.choice(all_chars)

print("Generated Password:", password)