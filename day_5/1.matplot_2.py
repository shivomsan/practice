import matplotlib.pyplot as plt 
import numpy as np 

x=(['sarvik','aaryan','shivom','veena'])
y=([70000,25000,30000,500000])
plt.plot(x,y, marker="^")
plt.title("Salary of employee")
plt.xlabel("NAme of employee")
plt.ylabel("SAlary")
plt.legend(["Salary"], loc="best")         #for defining the different line
plt.show()









