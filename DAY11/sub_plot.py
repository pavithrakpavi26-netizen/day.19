import matplotlib.pyplot as plt

x = [1,2,3,4,5,]
y1 = [ 10,20,30,40,50]
y2 = [30,25,35,20,25]

plt.figure(figsize=(8,4))
plt.subplot(1,2,1)
plt.plot(x,y1)
plt.title("increasing trend")
plt.subplot(1,2,2)
plt.plot(x,y2)
plt.title("decreasing trend")

plt.tight_layout()
plt.show()



