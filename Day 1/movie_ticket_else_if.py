# TASK — Movie Ticket Price System
# A cinema sells tickets at different prices depending on age:
# 0–5 years → Free
# 6–12 years → €5
# 13–17 years → €8
# 18–59 years → €12
# 60+ years → €6 (senior discount)
# Requirements:
# ask the user for their age (int)
# Use if, elif, else to determine the ticket price
# Print something like:
# Ticket price: €

age= int(input("Enter you age : "))
if age <=5:
    print("Your Ticket is free")
elif age <=12:
    print("Ticket price: €5")
elif age <=17:
    print("Ticket price: €8")
elif age <=59:
    print("Ticket price: €12")
else:
    print("Your ticke price is: 6 euro (senior discount)")