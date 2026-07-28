# Student Name: Tania Diaz
# Date: March 28, 2026
# Program Description: This program defines a Pet class and asks the user to
#                      enter a pet's name, animal type, and age. It then creates
#                      a Pet object and displays the data using getters.
# Time Spent: Approximately 1.5 hours
# Honor Code: I pledge that this program represents my own program code.
#             I received help from no one in designing and debugging my program.

# -----------------------------------------------------------------------------
# Pet Class Definition
# -----------------------------------------------------------------------------

class Pet:
    """A class that represents a pet with a name, animal type, and age."""

    # -- Constructor -----------------------------------------------------------
    def __init__(self, name, animal_type, age):
        """Initialize private attributes for the pet."""
        self.__name = name                # Private: pet's name
        self.__animal_type = animal_type  # Private: type of animal (e.g., Dog)
        self.__age = age                  # Private: pet's age in years

    # -- Setters ---------------------------------------------------------------
    def set_name(self, name):
        """Setter: assigns a value to the __name field."""
        self.__name = name

    def set_animal_type(self, animal_type):
        """Setter: assigns a value to the __animal_type field."""
        self.__animal_type = animal_type

    def set_age(self, age):
        """Setter: assigns a value to the __age field."""
        self.__age = age

    # -- Getters ---------------------------------------------------------------
    def get_name(self):
        """Getter: returns the value of the __name field."""
        return self.__name

    def get_animal_type(self):
        """Getter: returns the value of the __animal_type field."""
        return self.__animal_type

    def get_age(self):
        """Getter: returns the value of the __age field."""
        return self.__age


# -----------------------------------------------------------------------------
# Main Function
# -----------------------------------------------------------------------------

def main():
    # Local variables
    pet_name = ""
    pet_type = ""
    pet_age  = 0

    # Get pet data from the user
    pet_name = input('Enter the name of the pet: ')
    pet_type = input('Enter the type of animal: ')
    pet_age  = int(input('Enter the age of the pet: '))

    # Create an instance of Pet
    mypet = Pet(pet_name, pet_type, pet_age)

    # Display the data that was entered
    print('Here is the data that you entered: ')
    print('Pet name: ',    mypet.get_name())
    print('Animal type: ', mypet.get_animal_type())
    print('Age of pet: ',  mypet.get_age())

# Call the main function
main()