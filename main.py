# https://pynative.com/python-input-and-output-exercise/
# Exercise 5: Accept a list of 5 float numbers as an input from the user
"""
Expected Output:

[78.6, 78.6, 85.3, 1.2, 3.5]
"""

LIST = []

for x in range(5):
    n = input(f"Enter 5 numbers. {x+1}/5: ")
    o = float(n)
    LIST.append(o)

print(LIST)
