import matplotlib.pyplot as plt 
import numpy as np 

x=np.array([1,2,3,4,5,6,7,8,9,10])
y1=np.array([1,4,9,16,25,36,49,64,81,100])
y2=np.array([3,5,7,9,11,13,15,17,19,21])
y3=np.array([1,2,3,4,5,6,7,8,9,10])

line_style=dict( marker=".",
            markersize=10,
            markerfacecolor="#000080",
            markeredgecolor="#000080",
            linestyle="solid",
            linewidth=2,
            )

plt.plot(x,y1, color="#000080", **line_style)
plt.plot(x,y2, color="#2A9D8F", **line_style)
plt.plot(x,y3, color="#E9A825",**line_style)
plt.show()