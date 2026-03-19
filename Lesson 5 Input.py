# 1. The computer asks a question and waits for you to type
name = input("Hi there! I'm a computer. What is your name? ")

# The computer uses your name in a sentence
print("Nice to meet you, " + name + "! You have a very cool name.")

#2. The Silly Story Creator (Mad Libs)
#In this one, we ask for a few different things and mix them up into a funny sentence.

color = input("Pick a bright color: ")
animal = input("What is your favorite animal? ")
food = input("What is a food you love? ")

print("I once saw a " + color + " " + animal + " eating a giant " + food + "!")

#3. The Math Mind Reader
#Computers see everything as text at first. To do math, we have to tell Python that the input is a number using int() (which stands for integer).

# We use int() so the computer knows these are numbers, not just letters
age = int(input("How old are you? "))
next_year = age + 1

print("Wow! That means next year you will be " + str(next_year) + " years old!")