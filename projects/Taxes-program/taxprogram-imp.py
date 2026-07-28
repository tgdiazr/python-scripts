# Name: Tania Díaz
# Date: March 10, 2026
# Program: Tax Calculator (Single and Married Filers 2026)
# Description: This program prompts the user to enter their filing status
# and annual income. It calculates the federal income tax for single filers
# or married filing jointly according to the 2026 tax brackets.
# The program uses if-elif statements to determine which tax bracket
# the income falls into and computes the tax including the base tax
# from previous brackets. Two functions are used: one for single filers
# and one for married filers.
# Time Spent: 5 hours
#
# Honor Code: I pledge that this program represents my own
# program code. I received help from no one in designing
# and debugging my program.

# ------------------------------
# PSEUDOCODE:
# 1. Display welcome message
# 2. Prompt user: 1 = Single, 2 = Married
# 3. If status == 1, call calculate_single_tax()
#    Elif status == 2, call calculate_married_tax()
#    Else, print error message
#
# calculate_single_tax():
#   4. Prompt user for annual income
#   5. If income is in bracket 1 (0 - 11,925): tax = income * 10%
#      Elif income is in bracket 2 (11,926 - 48,475):
#           tax = 1,192.50 + (income - 11,925) * 12%
#      Elif income is in bracket 3 (48,476 - 103,350):
#           tax = 5,578.50 + (income - 48,475) * 22%
#      Elif income is in bracket 4 (103,351 - 197,300):
#           tax = 17,650.50 + (income - 103,350) * 24%
#      Elif income is in bracket 5 (197,301 - 250,525):
#           tax = 40,198.50 + (income - 197,300) * 32%
#      Elif income is in bracket 6 (250,526 - 626,350):
#           tax = 57,230.50 + (income - 250,525) * 35%
#      Elif income > 626,350:
#           tax = 188,769.25 + (income - 626,350) * 37%
#   6. Print tax amount
#
# calculate_married_tax():
#   4. Prompt user for annual income
#   5. If income is in bracket 1 (0 - 23,850): tax = income * 10%
#      Elif income is in bracket 2 (23,851 - 96,950):
#           tax = 2,385.00 + (income - 23,850) * 12%
#      Elif income is in bracket 3 (96,951 - 206,700):
#           tax = 11,157.00 + (income - 96,950) * 22%
#      Elif income is in bracket 4 (206,701 - 394,600):
#           tax = 35,302.00 + (income - 206,700) * 24%
#      Elif income is in bracket 5 (394,601 - 501,050):
#           tax = 80,398.00 + (income - 394,600) * 32%
#      Elif income is in bracket 6 (501,051 - 751,600):
#           tax = 114,462.00 + (income - 501,050) * 35%
#      Elif income > 751,600:
#           tax = 202,154.50 + (income - 751,600) * 37%
#   6. Print tax amount
# ------------------------------


def calculate_single_tax():

    income = float(input("Please enter your annual income: "))

    # 0 - 11,925 (10%)
    if (income >= 0) and (income <= 11925):
        tax_amount = income * 0.10

    # 11,926 - 48,475 (12%)
    elif (income >= 11926) and (income <= 48475):
        tax_amount = 1192.50 + ((income - 11925) * 0.12)

    # 48,476 - 103,350 (22%)
    elif (income >= 48476) and (income <= 103350):
        tax_amount = 5578.50 + ((income - 48475) * 0.22)

    # 103,351 - 197,300 (24%)
    elif (income >= 103351) and (income <= 197300):
        tax_amount = 17650.50 + ((income - 103350) * 0.24)

    # 197,301 - 250,525 (32%)
    elif (income >= 197301) and (income <= 250525):
        tax_amount = 40198.50 + ((income - 197300) * 0.32)

    # 250,526 - 626,350 (35%)
    elif (income >= 250526) and (income <= 626350):
        tax_amount = 57230.50 + ((income - 250525) * 0.35)

    # income > 626,350 (37%)
    elif income > 626350:
        tax_amount = 188769.25 + ((income - 626350) * 0.37)

    else:
        print("I did not recognize your input.")
        return

    # Display tax
    print("You need to pay: ${:,.2f} in taxes".format(tax_amount))


def calculate_married_tax():

    income = float(input("Please enter your annual income: "))

    # 0 - 23,850 (10%)
    if (income >= 0) and (income <= 23850):
        tax_amount = income * 0.10

    # 23,851 - 96,950 (12%)
    elif (income >= 23851) and (income <= 96950):
        tax_amount = 2385.00 + ((income - 23850) * 0.12)

    # 96,951 - 206,700 (22%)
    elif (income >= 96951) and (income <= 206700):
        tax_amount = 11157.00 + ((income - 96950) * 0.22)

    # 206,701 - 394,600 (24%)
    elif (income >= 206701) and (income <= 394600):
        tax_amount = 35302.00 + ((income - 206700) * 0.24)

    # 394,601 - 501,050 (32%)
    elif (income >= 394601) and (income <= 501050):
        tax_amount = 80398.00 + ((income - 394600) * 0.32)

    # 501,051 - 751,600 (35%)
    elif (income >= 501051) and (income <= 751600):
        tax_amount = 114462.00 + ((income - 501050) * 0.35)

    # income > 751,600 (37%)
    elif income > 751600:
        tax_amount = 202154.50 + ((income - 751600) * 0.37)

    else:
        print("I did not recognize your input.")
        return

    # Display tax
    print("You need to pay: ${:,.2f} in taxes".format(tax_amount))


# ---- Main Program ----

print("Tax program")

# Checks the status of the user: Single or Married
status = int(input("Are you Single or Married? If Single enter 1, if Married enter 2: "))

if status == 1:
    calculate_single_tax()

elif status == 2:
    calculate_married_tax()

else:
    print("I did not recognize your input.")