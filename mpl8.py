import matplotlib.pyplot as plt 
import numpy as np 

profits=np.random.normal(loc=1000, scale=100, size=100) 
profits=np.clip(profits)

plt.hist(profits, bins=10,
         color="green", 
         edgecolor="black")
plt.xlabel("Business Profit")
plt.ylabel("Quantities of Companies")
plt.show()