# Address Book App
# Author: Tania Diaz
# Date: 02/01/2026
# Description: This program asks the user for personal information and displays it using a function.

#Promp user for input
user_name = input("Enter your name: ")
user_address = input("Enter your address, with city, state and ZIP: ")
user_telephone = input("Enter your telephone number: ")
user_email = input("Enter your email: ")

#Function definition
def displayAddressBook(name, address, telephonenum, email):
    print("--- Address Book Information ---")
    print("Name: ", name)
    print("Address: ", address)
    print("Telephone: ", telephonenum)
    print("Email: ", email)

#Call the function
displayAddressBook(user_name, user_address, user_telephone, user_email)
