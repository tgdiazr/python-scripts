import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Your tuition data
tuition = 8000.00
data = []

for semester in range(1, 11):
    if semester > 1 and semester % 2 == 1:
        tuition = tuition * 1.03
    data.append({"Semester": f"Sem {semester}", "Tuition": tuition})

df = pd.DataFrame(data)

# Seaborn plot
plt.figure(figsize=(10, 6))
sns.lineplot(data=df, x="Semester", y="Tuition",
             marker="o", color="steelblue", linewidth=2)
plt.title("Projected Tuition Increase Over 5 Years", fontsize=16)
plt.xlabel("Semester")
plt.ylabel("Tuition Cost ($)")
plt.xticks(rotation=45)
plt.grid(True, linestyle="--", alpha=0.7)
plt.tight_layout()
plt.show()