import turtle

# ---------------------------------
# Name: Tania Diaz
# Date: 02/28/26
# Description: This program draws colorful hearts in a spiral pattern using a for loop.
# Time spent: 2 hours
# Honor Code:
# I pledge that this program represents my own program code.
# I received help from no one in designing and debugging my program.
# ---------------------------------

# Create turtle object
t = turtle.Turtle()
t.speed(0)  # Fastest speed

turtle.colormode(255)  # Enable RGB colors

# Function to draw one heart
def draw_heart():
    t.begin_fill()
    t.left(140)
    t.forward(100)

    t.circle(-50, 200)  # Left curve of heart
    t.left(120)
    t.circle(-50, 200)  # Right curve of heart

    t.forward(100)
    t.end_fill()
    t.setheading(0)  # Reset direction so hearts don’t distort


# Draw spiral of hearts
for i in range(36):
    # Create changing rainbow colors
    r = (i * 7) % 255
    g = (i * 3) % 255
    b = (i * 5) % 255

    t.pencolor(r, g, b)
    t.fillcolor(r, g, b)

    draw_heart()
    t.left(10)  # Rotate to create spiral effect

turtle.done()