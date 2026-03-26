#Myanmar Cities and their population

from matplotlib import pyplot as plt


dev_x=['Yangon','Mandalay','Mawlamyine','Taunggyi','Lashio','Myitkyina']
dev_y=[6.2,2.5,1.6,5.5,2.1,1.5];

#setting bar graph
plt.barh(dev_x,dev_y)

#describing labels of the graph
plt.ylabel('City Name')
plt.xlabel('Population')

#describing graph title
plt.title('Myanmar Cities and Their Population')

#show graph
plt.show()
