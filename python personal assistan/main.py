import os
from turtle import color

os.system('cls')
print ("hello world")
name = (input("What is your name? "))
age = int(input("How old are you? "))
color = input("What is your favorite color? ").lower()

print(f"Hello {name}, you are {age} years old and your favorite color is {color}.")

if age >= 18:
    print("You are an adult.")

elif age >= 13:
    print("You are a teenager.")

else :
    print("youre are very young!")