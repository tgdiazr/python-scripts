# Name: Tania Diaz 
# Date: February 16, 2026
# Program: Odd or Even
# Description: This program prompts the user to enter an integer
# and determines whether the number entered is odd or even.
# Time Spent: 45 minutes
#
# Honor Code: I pledge that this program represents my own
# program code. I received help from no one in designing
# and debugging my program.


def checkOddOrEven(userNumber):
    """
    This function determines whether a number is odd or even.
    Parameter: userNumber (int)
    Returns: None (prints result)
    """
    if userNumber % 2 == 0:
        print(f"{userNumber} is Even.")
    else:
        print(f"{userNumber} is Odd.")


def main():
    """    Main function that prompts user input and calls checkOddOrEven.
    Allows multiple tests.
    """
    continueProgram = "yes"

    while continueProgram.lower() == "yes":
        try:
            userInput = int(input("Enter an integer number: "))
            checkOddOrEven(userInput)
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

        continueProgram = input("Would you like to test another number? (yes/no): ")

    print("Program finished.")


# Call main function
main()
