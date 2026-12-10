# Program Name: FinalExam_Sprint2.py
# Course: IT3883/W01
# Student Name: Komi Sowu
# Due Date: 12/10/2026
# Assignment: Final Exam - Sprint 2
# Purpose: This program reads a pseudo-English statement describing
#          coins and converts the coins into a dollar amount.
#          This corrected version also checks for invalid input.
# Resources Used: Course materials, Google.


# Ask the user to enter a coin statement
coin_statement = input("Enter coin statement: ")

# Start the total at zero
total = 0.0

# Used to determine if an error was found
valid_input = True


# Check for blank input
if coin_statement.strip() == "":
    print("Error: No coin statement was entered.")
    valid_input = False


# Only continue if the input is not blank
if valid_input:

    # Split the statement wherever the word "and" appears
    coin_groups = coin_statement.split("and")

    # Process each group of coins
    for group in coin_groups:

        # Remove extra spaces
        group = group.strip()

        # Split group into quantity and denomination
        parts = group.split()

        # Make sure the group has a quantity and coin name
        if len(parts) < 2:
            print("Error: Invalid coin statement.")
            valid_input = False
            break

        # Try to convert the quantity into an integer
        try:
            quantity = int(parts[0])

        except ValueError:
            print("Error: Coin quantity must be a number.")
            valid_input = False
            break

        # Get the coin denomination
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

        else:
            print("Error: Unsupported coin denomination.")
            valid_input = False
            break


# Display the answer only if the input was valid
if valid_input:
    print(f"{total:.2f}")