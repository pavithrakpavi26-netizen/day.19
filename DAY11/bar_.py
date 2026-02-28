import matplotlib.pyplot as plt
products =["laptop", "mobiles", "tablets", "headphones", "smartphones"]
Sales = [100, 250, 150, 80, 200]
plt.bar(products, Sales)
plt.xlabel('Products')
plt.ylabel('Sales')
plt.title('Sales per product')
plt.show()