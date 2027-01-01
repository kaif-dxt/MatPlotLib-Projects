import matplotlib.pyplot as plt 
import numpy as np 

x1=np.array([1,2,3,4,4,5,6,66,88,10,140,40,50,0.9])
y1=np.array([4,6,6,7,8,10,5,100,1,47,23,21,9,14])

x2=np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
y2=np.array([40,39,38,37,36,35,34,33,32,31,30,29,28,27,26,25,24,23,22,21])

plt.scatter(x1,y1, color="maroon",
            alpha=0.5,
            label="X DATAS")

plt.scatter(x2,y2, color="blue",
            alpha=0.5,
            label="Y DATAS")

plt.xlabel("Random Generated Data Value")
plt.ylabel("Frequency of Data")
plt.legend()
plt.show()