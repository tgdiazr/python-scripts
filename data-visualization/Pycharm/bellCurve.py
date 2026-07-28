import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import math

# Parameters for the bell curve (normal distribution)
# Mean (mu) is the center of the curve
mu = 0
# Standard deviation (sigma) is proportional to the width of the curve
sigma = 1

# Generate x values: an array of 100 evenly spaced points from mean - 3*sigma to mean + 3*sigma
# This range covers most of the data in a normal distribution (99.7%)
x = np.linspace(mu - 3*sigma, mu + 3*sigma, 100)

# Calculate the probability density function (PDF) for each x value
# This gives the y values for the bell curve
y = norm.pdf(x, mu, sigma)

# Plotting the curve
plt.figure(figsize=(8, 6))
plt.plot(x, y, color='blue', linewidth=2)

# Adding labels and a title
plt.xlabel('X values')
plt.ylabel('Probability Density')
plt.title('Bell Curve (Normal Distribution) Demonstration')
plt.grid(True)

# Display the plot
plt.show()
