import random
import string

# User input
length = int(input("Enter password length: "))

use_symbols = input("Include symbols? (yes/no): ").lower()
use_numbers = input("Include numbers? (yes/no): ").lower()

# Characters to use
characters = string.ascii_letters

if use_numbers == "yes":
    characters += string.digits

if use_symbols == "yes":
    characters += string.punctuation

# Generate password
password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:", password)