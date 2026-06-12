import random
print("1. 2 digits")
print("2. 3 digits") 
choice=input("enter your choice(1/2):")
if choice=="1": 
 secret=random.randint(10,99)
else: 
 secret=random.randint(100,999)
guess = int(input("enter a number"))
while secret != guess:
    if guess > secret:
        print("lower")
        guess = int(input("enter a number"))
    elif guess < secret:
        print("higher")
        guess = int(input("enter a number"))
print("target is found")