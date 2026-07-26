# Name: Your Name Here
# Date: 02/15/2026
# Description: This program prompts the user to select a shape.
# Depending on the integer entered, the program draws a triangle,
# square, or circle using turtle graphics.
# Time Spent: 3 hours
# 
# Honor Code: I pledge that this program represents my own
# program code. I received help from no one in designing
# and debugging my program.

import turtle

# Function to draw a triangle
def drawTriangle():
    turtle.pensize(3)                 # Set pen thickness
    turtle.color("red")               # Set color
    turtle.begin_fill()               # Start filling shape
    
    for i in range(3):                # Loop 3 times for triangle
        turtle.forward(100)
        turtle.left(120)
    
    turtle.end_fill()                 # Stop filling

# Function to draw a square
def drawSquare():
    turtle.pensize(3)
    turtle.color("blue")
    turtle.begin_fill()
    
    for i in range(4):                # Loop 4 times for square
        turtle.forward(100)
        turtle.left(90)
    
    turtle.end_fill()

# Function to draw a circle
def drawCircle():
    turtle.pensize(3)
    turtle.color("green")
    turtle.begin_fill()
    
    turtle.circle(50)
    
    turtle.end_fill()

# Main function
def main():
    choice = int(input("Enter 1 for triangle, 2 for square, 3 for circle: "))
    
    if choice == 1:
        drawTriangle()
    elif choice == 2:
        drawSquare()
    elif choice == 3:
        drawCircle()
    else:
        print("Invalid choice. Please run program again.")

# Program execution starts here
main()

turtle.done()
