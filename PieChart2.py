import matplotlib.pyplot as plt
import numpy as np

data = np.array([25, 22, 25, 8,8])
mylabels = ["Python", "Java", "JavaScript", "C#","PHP"]
myexplode = [0.2, 0, 0, 0,0]

plt.pie(data, labels = mylabels,explode=myexplode)
plt.title("Most Popular Programming Language 2024")
plt.legend(["Python", "Java", "JavaScript", "C#","PHP"])
plt.show()