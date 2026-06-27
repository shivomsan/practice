import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt 

x=np.array([1,2,3,4])
y=np.array([5,6,7,8])
z=np.array([9,10,11,12])
plt.plot(x,y,z)
plt.show()

#                                                   Show the graph

plt.plot(x,y)
plt.plot(x,z)
plt.title("Graph")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.legend(["first line","second line"], loc="best")         #for defining the different line
plt.show()




plt.plot(x,y,color="r", marker ="o")               #changing the color of the line in the graph
plt.plot(x,z,color="b", marker ="^")               #changing the color of the line in the graph
plt.title("Graph")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.legend(["first line","second line"], loc="best")   #for defining the different line
plt.show()
