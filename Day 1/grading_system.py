# Task 1.3 – Grading System
# Write a program that:
# Asks the user for a score from 0–100.
# Prints grade:
# 90–100 → "Grade: A"
# 80–89 → "Grade: B"
# 70–79 → "Grade: C"
# 60–69 → "Grade: D"
# Below 60 → "Grade: F"
# Requirements:
# Use if / elif / else.
# Validate that score is between 0 and 100 (simple check; if invalid, print error).

score = int(input("enter your score (0-100): "))
if score >= 90:
    print("Grade : A")
elif score >=80 :
    print("Grade :B")
elif score >=70:
    print("Grade : c")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")
