'''1. Strings (str) - The "Text" BinAnything inside quotation marks is a string. It can be letters, sentences, or even numbers that act like text.'''
name = "Flash"
message = "I love coding!"
fake_number = "100"  # This is text, not a math number!

print(name + " says: " + message)

'''2. Integers (int) - The "Whole Number" BinThese are numbers without any decimals. Use these for counting things like apples, years, or game scores.'''

score = 50
level = 2
lives = 3

# You can do math with these immediately
final_score = score * level
print("Your total score is:", final_score)

'''3. Floats (float) - The "Decimal" BinFloats are numbers with a decimal point. Use these for money, measuring height, or anything that needs to be precise.'''
price = 19.99
height = 1.5
pi = 3.14

print("The price of the toy is:", price)

'''4. Booleans (bool) - The "Yes/No" BinThis is the simplest data type. It only has two options: True or False. It’s like a light switch!'''
is_game_over = False
is_sunny = True

print("Is the game over?", is_game_over)


'''🛠️ The "Check My Type" TrickIf you aren't sure what bin a piece of information is in, you can ask Python using the type() function.'''

something = 10.5

# This will tell you it's a 'float'
print(type(something))
