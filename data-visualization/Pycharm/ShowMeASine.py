import numpy as np
import matplotlib.pyplot as plt

# 1. Create a NumPy array with 256 points from -π to +π
x = np.linspace(-np.pi, np.pi, 256, endpoint=True)

# 2. Compute sine and cosine values using NumPy
c, s = np.cos(x), np.sin(x)

# 3. Create the plot
plt.figure(figsize=(8, 4))
plt.plot(x, c, color="blue", linewidth=2.5, linestyle="-", label="Cosine")
plt.plot(x, s, color="red", linewidth=2.5, linestyle="-", label="Sine")

# 4. Add styling
plt.title("Sine and Cosine Waves")
plt.legend(loc="upper left")
plt.grid(True)

# 5. Display the plot in PyCharm
plt.show()
