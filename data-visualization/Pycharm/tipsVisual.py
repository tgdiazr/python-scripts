import matplotlib.pyplot as plt
import seaborn as sns

# 1. Apply the default Seaborn theme for better aesthetics
sns.set_theme()

# 2. Load an example dataset provided by Seaborn
# This creates a pandas DataFrame of the "tips" dataset
tips = sns.load_dataset("tips")

# 3. Create a visualization (a relational plot)
# 'data' specifies the DataFrame
# 'x' and 'y' specify the columns for the axes
# 'hue' specifies a column to color the points by
sns.relplot(
    data=tips,
    x="total_bill",
    y="tip",
    hue="time"
)

# 4. Add a title to the plot
plt.title("Total Bill vs. Tip by Time of Day")

# 5. Display the visualization
# This command is necessary for the plot to appear in most Python environments (like scripts or non-Jupyter notebooks)
plt.show()
