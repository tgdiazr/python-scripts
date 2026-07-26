import numpy as np
import matplotlib.pyplot as plt

def plot_conic_section(a, b, c, d, e, f, title):
    """
    Plots a conic section defined by the general equation:
    ax^2 + bxy + cy^2 + dx + ey + f = 0
    """
    # Create a grid of x and y values
    # Adjust the range as needed for different conics
    x = np.linspace(-10, 10, 400)
    y = np.linspace(-10, 10, 400)
    x, y = np.meshgrid(x, y)

    # Calculate the value of the equation at each point on the grid
    equation_values = a*x**2 + b*x*y + c*y**2 + d*x + e*y + f

    # Plot the contour where the equation value is zero (or very close to it)
    plt.figure(figsize=(6, 6))
    # Use contourf to fill the region defined by the conic inequality for better visualization
    # We are interested in the boundary where the value is close to 0
    plt.contour(x, y, equation_values, levels=[0], colors='k') 
    
    # Add axes for reference
    plt.axhline(0, color='gray', linestyle='--', linewidth=0.5)
    plt.axvline(0, color='gray', linestyle='--', linewidth=0.5)
    
    plt.title(title)
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.gca().set_aspect('equal', adjustable='box') # Ensure equal aspect ratio for proper shape
    plt.show()

# --- Example Conic Sections ---

# 1. Ellipse (A and C have the same sign, B^2 - 4AC < 0)
# Equation: x^2 + 2y^2 - 4x + 6y - 5 = 0
# A=1, B=0, C=2, D=-4, E=6, F=-5
plot_conic_section(a=1, b=0, c=2, d=-4, e=6, f=-5, title="Ellipse")

# 2. Hyperbola (B^2 - 4AC > 0)
# Equation: x^2 - y^2 - 1 = 0
# A=1, B=0, C=-1, D=0, E=0, F=-1
plot_conic_section(a=1, b=0, c=-1, d=0, e=0, f=-1, title="Hyperbola")

# 3. Parabola (B^2 - 4AC = 0, one of A or C is zero)
# Equation: y^2 - x = 0 (or y^2 - x + 0*xy + ...)
# A=0, B=0, C=1, D=-1, E=0, F=0
plot_conic_section(a=0, b=0, c=1, d=-1, e=0, f=0, title="Parabola")
