# dashboard.py

import matplotlib.pyplot as plt

# ----- Data -----
categories = ['Electronics', 'Clothing', 'Home']
sales = [300, 450, 200]

# Line plot data (example: monthly total sales trend)
months = [1, 2, 3, 4, 5]
monthly_sales = [700, 800, 750, 900, 950]

# First subplot: Bar Chart
plt.subplot(1, 2, 1)
plt.bar(categories, sales)
plt.title("Sales by Category")
plt.xlabel("Product Category")
plt.ylabel("Sales")

# Second subplot: Line Plot
plt.subplot(1, 2, 2)
plt.plot(months, monthly_sales)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

# Adjust layout to prevent overlap
plt.tight_layout()

# Show dashboard
plt.show()
