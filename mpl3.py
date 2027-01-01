import matplotlib.pyplot as plt
import numpy as np
x=np.array([1,2,3,4,5,6,7,8,9,10])
y1=np.array([1,4,9,16,25,36,49,64,81,100])
y2=np.array([3,5,7,9,11,13,15,17,19,21])
y3=np.array([10,20,30,40,50,60,70,60,90,100])

plt.title("Graph Of Functions",
                            fontsize=10,
                            font="Times New Roman",
                            fontweight="bold")
plt.xlabel("Domain", font="Arial")
plt.ylabel("Codomain", font="Arial")
plt.plot(x,y1, color="blue", label="Quadratic", marker='.')
plt.plot(x,y2, color="red", label="Linear", marker=".")
plt.plot(x,y3, color="green", label="Custom", marker=".")
plt.show()