'''1. Basic Math: Addition and Subtraction
You can use + and - just like in a math workbook.'''

# Fixed numbers (Variables)
apples = 15
eaten = 4

# The minus operator
remaining = apples - eaten

print("I had 15 apples and ate 4.")
print("Now I have", remaining, "apples.")

'''2. Fast Math: Multiplication (*) and Division (/)
In Python, we use the asterisk (*) to multiply and the forward slash (/) to divide.'''

# Calculating total stickers in 5 packs
packs = 5
stickers_per_pack = 10

total = packs * stickers_per_pack
print("Total stickers:", total)

# Dividing a pizza
slices = 8
people = 4

each = slices / people
print("Each person gets", each, "slices.")

'''3. The "Secret" Operators: Floor (//) and Modulo (%)
These are two of the coolest operators because they handle division in special ways.

Floor Division (//): Gives you the answer as a whole number (it "chops off" the decimal).

Modulo (%): Only gives you the remainder (what is left over).'''

total_sweets = 11
kids = 3

# How many whole sweets does each kid get?
per_kid = total_sweets // kids  # Result is 3

# How many are left over in the jar?
left_over = total_sweets % kids  # Result is 2

print("Each kid gets", per_kid, "sweets.")
print("There are", left_over, "left in the jar.")

'''4. Power Up: The Exponent Operator (**)If you want to multiply a number by itself many times (like $2 \times 2 \times 2$), you use two asterisks.'''

# 2 to the power of 3 (2 * 2 * 2)
result = 2 ** 3

print("2 cubed is:", result)

#Operator Cheat Sheet
'''Symbol           What it does            Example                Result
    +                  Adds                 10 + 5.                 15
    -,              Subtracts,              10 - 5,                  5
    *,              Multiplies,             10 * 5,                 50
    /,               Divides,               10 / 4,                 2.5
    //,             Whole Number Divide,    10 // 4,                 2
    %,              Remainder,              10 % 4,                  2
    **,             Power/Exponent,         10 ** 2,                100'''
