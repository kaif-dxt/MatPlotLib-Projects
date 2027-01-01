import matplotlib.pyplot as plt 
import numpy as np 

countries=np.array(["X", "Y", "Z", "A", "B", "C", "D", "E"])
GDP=np.array([10,100,50,25,37.5,66,11,34.4])
colors=["#244f76", "#4e79a7", "#76b7b2", "#2D6A4F", "#edc949", "#DDA15E", "#af7aa1", "#bab0ab"]

plt.title("GDP of Asian Countries")
plt.pie(GDP, labels=countries,
        autopct="%1.1f%%",
        colors=colors, 
        explode=[0,0.3,0,0,0,0,0,0],
        shadow=True)
plt.axis("equal")
plt.show()