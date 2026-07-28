## Name: Tania Diaz
# Date: March 13, 2026
# Program: Odd or Even Counter
# Description: This program generates 100 random integers between 1 and 100
# and counts how many are odd and how many are even.
# Time Spent: 2 hours
#
# Honor Code: I pledge that this program represents my own
# program code. I received help from no one in designing
# and debugging my program.

import random

even_count = 0
odd_count = 0

def check_odd_or_even(num):
    """
    This function determines whether a number is odd or even.
    Parameter: num (int)
    Returns: None (prints result)
    """
    if num % 2 == 0:
        print(f"{num} is Even.")
    else:
        print(f"{num} is Odd.")

# Generate 100 random numbers and check each one
for i in range(100):
    num = random.randint(1, 100)
    check_odd_or_even(num)
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

# Display final counts
print(f"\nTotal Even numbers: {even_count}")
print(f"Total Odd numbers: {odd_count}")
