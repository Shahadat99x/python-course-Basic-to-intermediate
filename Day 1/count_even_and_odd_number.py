# Count Even and Odd Numbers
# Write a program that:
# Asks the user how many numbers they want to check.
# Uses a for loop to take each number one by one.
# Uses an if/else condition inside the loop to check whether each number is even or odd.
# At the end, prints:
# Total even numbers
# Total odd numbers

number = int(input("How many numbers: ?"))
even_count=0
odd_count=0

for i in range(number):
    value = int(input("enter a number"))
 
    if value % 2 == 0:
        print("Even")
        even_count += 1
    else:
        print("odd")
        odd_count += 1
        
print(f"Even : {even_count} | odd: {odd_count}") #space is serious matter in python

