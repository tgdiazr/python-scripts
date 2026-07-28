# ---------------------------------
# Name: Tania Diaz
# Date: 02/28/26
# Description: This program draws colorful circles in a spiral pattern using a for loop.
#              The user can choose the size of the circles and the direction of the spiral.
# Time spent:
# Honor Code:
# I pledge that this program represents my own program code.
# I received help from no one in designing and debugging my program.
# ---------------------------------

import turtle

# --- Questions for the user ---
print("How big do you want the circles?")
print("  1. Small  (50px)")
print("  2. Medium (100px)")
print("  3. Large  (150px)")
option = input("Choose an option (1-3): ").strip() or "2"
radios = {"1": 50, "2": 100, "3": 150}
radius = radios.get(option, 100)

direction = input("Spin left or right? (l/r) [l]: ").strip().lower() or "l"

# named constants - always capital
NUM_CIRCLES = 36
ANGLE = 10
ANIMATION_SPEED = 0

t = turtle.Turtle()
t.speed(ANIMATION_SPEED)
colors = ["red", "blue", "green", "purple"]

# draw 36 circles, tilted 10 degrees each time
for x in range(NUM_CIRCLES):
    t.pencolor(colors[x % len(colors)])
    t.circle(radius)
    if direction == "r":
        t.right(ANGLE)
    else:
        t.left(ANGLE)

turtle.done()
