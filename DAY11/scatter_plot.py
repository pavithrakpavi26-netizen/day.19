import matplotlib.pyplot as plt
study_hours = [1,2,3,4,5]
marks = [ 40,50,60,70,80]
plt.scatter(study_hours,marks)

plt.xlabel("study_hours")
plt.ylabel("marks")
plt.title("scatter plot")
plt.show()