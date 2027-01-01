import matplotlib.pyplot as plt 
import numpy as np 

countries=["X", "Y", "Z", "A", "B", "C", "D", "E"]
GDP=np.array([10,100,50,25,37.5,66,0.1,34.4])

plt.title("GDP of Countries of Asia")
plt.xlabel("Countries")
plt.ylabel("GDP")
plt.bar(countries,GDP, color="green")
plt.show()
