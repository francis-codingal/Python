'''1. The int() Translator (Text to Whole Number)
When you get a number from input(), it always starts as a String. To do math, you must cast it to an Integer.'''
# The computer hears "10" as a word
age_string = "10" 

# We cast it to an integer
age_number = int(age_string)

# Now we can do math!
next_year = age_number + 1

print("Next year you will be:", next_year)
'''2. The str() Translator (Number to Text)
If you want to print a number in the middle of a sentence using the + sign, you have to turn the number into a String first.'''

score = 100

# This would crash: print("Your score is " + score)
# So we cast the number to a string first!
print("Your score is " + str(score))


'''3. The float() Translator (Whole Number to Decimal)
If you have a whole number but you want it to be more precise (like adding cents to dollars), you can cast it to a Float.'''

dollars = 5

# Turn the whole number 5 into the decimal 5.0
precise_money = float(dollars)

print(precise_money) # This will print 5.0

'''4. The bool() Translator (Is it Empty?)
Python can even turn things into Booleans (True or False). Usually, if a string has something in it, it is True. If it's empty, it's False.'''


name = "Zelda"
empty_space = ""

print(bool(name))         # Prints: True
print(bool(empty_space))  # Prints: False