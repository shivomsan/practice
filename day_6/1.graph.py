from matplotlib import pyplot as plt
import numpy as np

ar=np.linspace(-np.pi,np.pi,50)
ar1=np.sin(ar)
ar2=np.cos(ar)
plt.figure(figsize=(15,4),dpi=100)
plt.plot(ar,ar1,color="red",linewidth=7,linestyle='-.',alpha=0.5)
plt.plot(ar,ar2,color="green",linewidth=7,linestyle='dotted',alpha=0.5)
plt.xlim(-1,1)
plt.xticks(np.linspace(-1,1,20))
plt.ylim(0,1)
plt.yticks(np.linspace(0,1,20))
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.legend(['sin plot','cos plot'],loc="upper left",title="Index")
#plt.savefig("First Figure")
plt.show()