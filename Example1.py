
import matplotlib.pyplot as plt

y = ['Frogs', 'Hogs', 'Dogs', 'Logs']
arr1 = [15, 30, 45, 10]
posh=0.5
plt.barh(posh,arr1,2)
plt.yticks(posh+0.5,y)
arr2= [15, 30, 45, 10]
plt.barh(posh+0.5,arr2,2)
plt.yticks(posh+0.5,y)
arr3 = [15, 30, 45, 10]

plt.barh(posh+1.0,y,2)
plt.yticks(posh+0.5,y)

plt.show()