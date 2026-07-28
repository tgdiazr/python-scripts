# ---------------------------------
# Name: Tania Diaz
# Date: 03/01/26
# Description: This program asks the user to enter positive numbers.
# The user enters a negative number to stop. The program calculates
# and displays the sum of all positive numbers entered.
# Time spent: 2 hours
# Honor Code:
# I pledge that this program represents my own program code.
# I received help from no one in designing and debugging my program.
# ---------------------------------

# Function to calculate the sum of positive numbers
def calculate_sum():
    total = 0  # Variable to store the running total

    # Loop continues until user enters a negative number
    while True:
        number = float(input("Enter a positive number (negative to stop): "))

        if number < 0:
            break  # Exit the loop if number is negative

        total += number  # Add positive number to total

    print("The sum of the positive numbers is:", total)


# Call the function
calculate_sum()

