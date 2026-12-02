# Morgan Martin 
# 12/2/26
# lab #3 Amesty

# Ask the user for 3 integers, a, b, and c
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
c = int(input("Enter third integer: "))

# Print the 3 input values
print(a, b, c)

# Sort the 3 numbers without using lists (using if/else logic)
if a <= b and a <= c:
    first = a
    if b <= c:
        second = b
        third = c
    else:
        second = c
        third = b
elif b <= a and b <= c:
    first = b
    if a <= c:
        second = a
        third = c
    else:
        second = c
        third = a
else:
    first = c
    if a <= b:
        second = a
        third = b
    else:
        second = b
        third = a

# Print the 3 sorted numbers
print(first, second, third)
