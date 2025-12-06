# Task 1.4 – Multiplication Table
# Write a program that:
# Asks for an integer n.
# Prints the multiplication table of n from 1 to 10.
# Example for n = 3:
# 3 x 1 = 3
# 3 x 2 = 6
# …
# 3 x 10 = 30
# Requirements:
# Use a for loop

n = int(input("Enter a number: "))
for i in range(1,11):
    print(f"{n}*{i}={n*i}")