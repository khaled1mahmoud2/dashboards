import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
data = pd.read_excel("supermarket_sales_dataset.xlsx")

# Sales by Category
category = data.groupby("Category")["Sales (EGP)"].sum()

category.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

# Sales by Branch
branch = data.groupby("Branch")["Sales (EGP)"].sum()

branch.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales by Branch")
plt.ylabel("")
plt.show()