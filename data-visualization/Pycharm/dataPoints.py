import matplotlib.pyplot as plt

# Define the data points using Python lists
x_data = [1, 2, 3, 4, 5, 6, 7]
y_data = [2, 3, 5, 4, 6, 8, 7]

# Create a scatter plot to demonstrate the data points
plt.scatter(x_data, y_data, color='red', marker='o')

# Add labels and a title
plt.xlabel('X Value')
plt.ylabel('Y Value')
plt.title('Demonstration of Data Points using Matplotlib Scatter Plot')

# Display the plot
plt.show()
