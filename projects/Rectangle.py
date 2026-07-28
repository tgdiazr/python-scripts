# Student Name: Tania Diaz
# Date: March 28, 2026
# Program Description: This program defines a Rectangle class with width and
#                      height attributes, a constructor, getters, setters, and
#                      methods to calculate area and perimeter. A test program
#                      creates two Rectangle objects and displays their data.
# Time Spent: Approximately 1.5 hours
# Honor Code: I pledge that this program represents my own program code.
#             I received help from no one in designing and debugging my program.

# -----------------------------------------------------------------------------
# Rectangle Class Definition
# -----------------------------------------------------------------------------

class Rectangle:
    """A class that represents a rectangle with a width and height."""

    # -- Constructor -----------------------------------------------------------
    def __init__(self, width=1, height=2):
        """Initialize rectangle with given width and height.
           Default values: width = 1, height = 2."""
        self.__width = width    # Private: width of the rectangle
        self.__height = height  # Private: height of the rectangle

    # -- Setters ---------------------------------------------------------------
    def setWidth(self, width):
        """Setter: assigns a value to the width field."""
        self.__width = width

    def setHeight(self, height):
        """Setter: assigns a value to the height field."""
        self.__height = height

    # -- Getters ---------------------------------------------------------------
    def getWidth(self):
        """Getter: returns the value of the width field."""
        return self.__width

    def getHeight(self):
        """Getter: returns the value of the height field."""
        return self.__height

    # -- Methods ---------------------------------------------------------------
    def getArea(self):
        """Returns the area of the rectangle (width * height)."""
        return self.__width * self.__height

    def getPerimeter(self):
        """Returns the perimeter of the rectangle (2 * width + 2 * height)."""
        return 2 * self.__width + 2 * self.__height


# -----------------------------------------------------------------------------
# Test Program
# -----------------------------------------------------------------------------

def main():
    """Create two Rectangle objects and display their properties."""

    # Create rectangle 1: width=4, height=40
    rect1 = Rectangle(4, 40)

    # Create rectangle 2: width=3.4, height=35.7
    rect2 = Rectangle(3.4, 35.7)

    # Display rectangle 1 info
    print("Rectangle 1:")
    print(f"  Width     : {rect1.getWidth()}")
    print(f"  Height    : {rect1.getHeight()}")
    print(f"  Area      : {rect1.getArea()}")
    print(f"  Perimeter : {rect1.getPerimeter()}")

    print()

    # Display rectangle 2 info
    print("Rectangle 2:")
    print(f"  Width     : {rect2.getWidth()}")
    print(f"  Height    : {rect2.getHeight()}")
    print(f"  Area      : {rect2.getArea():.2f}")
    print(f"  Perimeter : {rect2.getPerimeter():.2f}")


# -- Entry point ---------------------------------------------------------------
main()
