import matplotlib.pyplot as plt
import numpy as np

data = np.array([35, 25, 25, 15])
mylabels = ["Computer Basic", "Excel", "Graphic Design", "Web Design"]

plt.pie(data, labels = mylabels)
plt.show()