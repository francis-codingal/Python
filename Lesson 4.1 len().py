#1. The "Shouter" and the "Whisperer"
#Python has built-in tricks to change how strings look. You can make your input all uppercase (shouting) or all lowercase (whispering).
message = input("Type a secret message: ")

print("The Shouter says: " + message.upper() + "!!")
print("The Whisperer says: " + message.lower() + "...")

#2. The Name Reverser
#Did you know you can flip a string backward? It makes names sound like magic spells!
name = input("Enter your name to see it in reverse: ")

# This bit of code [::-1] is a Python trick to flip text backward
reversed_name = name[::-1]

print("Your magic wizard name is: " + reversed_name)

#3. Word Counter
#The len() function (short for "length") tells you how many characters are in a string, including the spaces!
sentence = input("Type a long sentence: ")
length = len(sentence)

print("That sentence is " + str(length) + " characters long!")


#Activity: Calculate the "Dog Age." Ask for the user's age, multiply it by 7, and tell them how old they would be if they were a dog.

'''Key Things to Remember
Quotes Matter: In your code, strings always live inside "double quotes" or 'single quotes'.

Adding Strings: When you use + with strings, it doesn't do math; it just sticks them together (this is called concatenation).

Everything is a String: If you type 123 into an input(), Python sees it as the text "123", not the number one-hundred and twenty-three, unless you convert it!'''