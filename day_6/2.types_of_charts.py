#                                  scatter plot
import matplotlib.pyplot as plt 
import numpy as np 

ar1=([1,2,3,4,5,6])
ar2=([55,66,22,55,33,55])

plt.scatter(ar1,ar2)
plt.show()


#                                 pie-chart
import matplotlib.pyplot as plt 
import numpy as np 

ar1=([1,2,3,4,5,6])
ar2=([55,66,22,55,33,55])

plt.pie(ar1)
plt.show()

#                                            bar

import matplotlib.pyplot as plt 
import numpy as np 

ar1=([1,2,3,4,5,6])
ar2=([55,66,22,55,33,55])

plt.bar(ar1,ar2)
plt.show()

'''#                           histogrram


import matplotlib.pyplot as plt 
import numpy as np 

ar1=([1,2,3,4,5,6])
ar2=([55,66,22,55,33,55])

plt.hist(ar1,ar2)
plt.show()
'''
 
#                                  graph

d=np.array([2,3,1,2])
ar1=d**2
ar2=d**2

plt.plot(d,ar1,color="green")
plt.plot(d,color='red')
plt.title("First Graph")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
#plt.legend(["ABC"])
plt.show()


#                                             Graph
d=np.array([2,3,1,2])
ar1=np.sin(d)
ar2=np.cos(d)
plt.plot(d,ar1)
plt.show()

#                                            3-D  GRAPH

import  mpl_toolkits.mplot3d

import matplotlib.pyplot as plt
import numpy as np 


fig=plt.figure()
ax=plt.axes(projection='3d',facecolor='green')
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.set_zlabel("Z-axis")
plt.show()






fig=plt.figure()

ax=fig.add_subplot(111,projection='3d',facecolor='red')
x=[1,2,3,4,5,6,22,55,33,66]
y=[3,5,3,4,2,5,4,5,6,5]
z=[1,5,13,29,22,3,66,2,33,55]
ax.scatter(x,y,z,color='cyan')
ax.set_xlabel("X-axis")
ax.set_ylabel("Y-axis")
ax.set_zlabel("Z-axis")
plt.show()


