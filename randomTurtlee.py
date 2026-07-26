# Student Name: Tania Diaz
# Date: March 28, 2026
# Program Description: This program uses Python Turtle graphics to draw
#                      colorful stars in random positions, sizes, and colors
#                      on the screen. It uses the random module to generate
#                      unpredictable and fun visual patterns each time it runs.
# Time Spent: Approximately 1.5 hours
# Honor Code: I pledge that this program represents my own program code.
#             I received help from no one in designing and debugging my program.

import turtle
import random

# ── Setup the screen ──────────────────────────────────────────────────────────
def setupScreen():
    """Configure the turtle screen with a black background."""
    screen = turtle.Screen()
    screen.bgcolor("black")        # Black background for contrast
    screen.title("Random Stars - Tania Diaz")
    screen.tracer(0)               # Turn off animation for speed
    return screen

# ── Draw a single star ────────────────────────────────────────────────────────
def drawStar(t, x, y, size, color):
    """Draw a star at position (x, y) with given size and color."""
    t.penup()
    t.goto(x, y)                   # Move to random position
    t.pendown()
    t.color(color)                 # Set random color
    t.begin_fill()
    for i in range(5):             # A star has 5 points
        t.forward(size)            # Draw side of star
        t.right(144)               # Turn 144 degrees for star shape
    t.end_fill()

# ── Generate random color ─────────────────────────────────────────────────────
def randomColor():
    """Return a random bright color from a predefined list."""
    colors = [
        "red", "orange", "yellow", "cyan", "magenta",
        "lime", "white", "pink", "gold", "aquamarine",
        "coral", "violet", "turquoise", "hotpink", "springgreen"
    ]
    return random.choice(colors)   # Pick a random color from the list

# ── Draw all the random stars ─────────────────────────────────────────────────
def drawRandomStars(t, count):
    """Draw a given number of stars in random positions and sizes."""
    for i in range(count):
        x    = random.randint(-350, 350)   # Random x position on screen
        y    = random.randint(-250, 250)   # Random y position on screen
        size = random.randint(10, 80)      # Random star size
        color = randomColor()              # Random color
        drawStar(t, x, y, size, color)    # Draw the star

# ── Main function ─────────────────────────────────────────────────────────────
def main():
    """Set up the screen, create the turtle, and draw random stars."""
    screen = setupScreen()

    # Create and configure the turtle
    t = turtle.Turtle()
    t.speed(0)                     # Fastest drawing speed
    t.hideturtle()                 # Hide the turtle cursor

    # Draw 50 random stars
    drawRandomStars(t, 50)

    # Update the screen all at once (works with tracer off)
    screen.update()

    # Keep window open until clicked
    screen.exitonclick()

# ── Entry point ───────────────────────────────────────────────────────────────
main()
