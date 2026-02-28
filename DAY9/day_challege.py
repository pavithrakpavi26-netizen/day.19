import numpy as np

pm_values = np.array([85, 90, 78, 120, 95, 130, 100])

# Task 1: Average PM2.5 level
average_pm = pm_values.mean()

# Task 2: Days where PM2.5 exceeded 100
unhealthy_days = pm_values[pm_values > 100]

# Task 3: Percentage of unhealthy days
percentage_unhealthy = (len(unhealthy_days) / len(pm_values)) * 100

print("Average PM2.5 Level:", average_pm)
print("Unhealthy PM2.5 Values (>100):", unhealthy_days)
print("Percentage of Unhealthy Days:", percentage_unhealthy, "%")