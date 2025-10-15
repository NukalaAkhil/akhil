# password_generator.py
import random
import string

def generate_password(length=10):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

if __name__ == "__main__":
    print(" Random Password Generator")
    n = int(input("Enter password length: "))
    print("Generated Password:", generate_password(n))
i have edited
i am
