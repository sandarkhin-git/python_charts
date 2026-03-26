#2024 April Entrolled Student List
import numpy as np
from matplotlib import pyplot as plt


dev_x=('Java','C#','Python','CPP','PHP')
dev_y=[20,25,23,6,10]
#sorted_y=dev_y.sort(reverse=True)
sorted_y=dev_y.sort()
plt.barh(dev_x,dev_y,data=sorted_y)
plt.ylabel('Subjects')
plt.xlabel('Populations')
plt.title('2024 April Northern City Enrolled Programming Students')

plt.show()
