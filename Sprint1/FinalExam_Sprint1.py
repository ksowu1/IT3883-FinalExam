# Program Name: FinalExam_Sprint1.py
# Course: IT3883/W01
# Student Name: Komi Sowu
# Due Date: 12/10/2026
# Assignment: Final Exam - Sprint 1
# Purpose: The program reads a pseudo-English statement describing
#          coins and converts the coins into a dollar amount.
# Resources Used: Course materials, Google.

# Ask the user to enter a coin statement
coin_statement = input("Enter coin statement: ")

# Start the total at zero
total = 0.0

# Split the statement wherever the word "and" appears
coin_groups = coin_statement.split("and")


# Process of each group of coins
for group in coin_groups:

    # Remove extra spaces from the group
    group = group.strip()

    # Split the group into quantity and denomination
    parts = group.split()

    quantity = int(parts[0])
    denomination = parts[1].lower()

    # Determine the value of the coin
    if denomination == "penny" or denomination == "pennies":
        total = total + (quantity * 0.01)

    elif denomination == "nickel" or denomination == "nickels":
        total = total + (quantity * 0.05)

    elif denomination == "dime" or denomination == "dimes":
        total = total + (quantity * 0.10)

    elif denomination == "quarter" or denomination == "quarters":
        total = total + (quantity * 0.25)


# Display the final dollar amount
print(f"{total:.2f}")