import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../week1day3/customers_cleaned.csv")
print(df.head())

# 1. Bar Plot
plt.figure(figsize=(8,6))
df["Contract"].value_counts().plot(kind="bar", color="skyblue")
plt.title("Contract Count - Bar Plot")
plt.xlabel("Contract")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("bar_contract.png")
plt.close()

# 2. Scatter Plot - MonthlyCharges vs tenure
plt.figure(figsize=(8,6))
sns.scatterplot(data=df, x="tenure", y="MonthlyCharges", hue="Contract")
plt.title("Tenure vs MonthlyCharges - Scatter")
plt.tight_layout()
plt.savefig("scatter_charges.png")
plt.close()

# 3. Box Plot
plt.figure(figsize=(8,6))
sns.boxplot(data=df, x="Contract", y="MonthlyCharges")
plt.title("MonthlyCharges by Contract - Box Plot")
plt.tight_layout()
plt.savefig("box_contract.png")
plt.close()

# 4. Line Plot
plt.figure(figsize=(8,6))
plt.plot(df["user_id"], df["MonthlyCharges"], marker="o")
plt.title("MonthlyCharges Trend - Line Plot")
plt.xlabel("User ID")
plt.ylabel("MonthlyCharges")
plt.tight_layout()
plt.savefig("line_charges.png")
plt.close()

print("All 4 plots saved!")