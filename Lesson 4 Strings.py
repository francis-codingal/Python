#1. Sticking Words Together
#You can use the + sign to join two strings. This is like using a glue stick to make a longer sentence.
first_word = "Super"
second_word = "Hero"

# Glue them together!
full_name = first_word + second_word

print("My name is " + full_name)

#2. The Word Multiplier
#Did you know you can multiply text? In Python, if you multiply a string by a number, it repeats it!

laugh = "Ha"

# Multiply the string by 5
big_laugh = laugh * 5

print("The joker said: " + big_laugh)

#3. Mixing Text and Numbers
#If you want to print a sentence that has a number in it, you can just use a comma in the print() function. It’s the easiest way to keep things tidy.

name = "Alex"
score = 100

# The comma adds a space for you automatically!
print("Great job", name, "your score is", score)

'''4. String "Magic" Tricks
You can change how your text looks without asking for any new information:

.upper(): Makes everything HUGE.

.lower(): Makes everything tiny.

.replace(): Swaps one word for another.'''

secret_message = "i love coding"

print(secret_message.upper())          # Prints: I LOVE CODING
print(secret_message.replace("i", "we")) # Prints: we love coding