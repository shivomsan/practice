import matplotlib.pyplot as plt
import numpy as np

X=np.linspace(5,10)          #   (np.linspace) Function returns number spaces evenly w.r.t interval.
C=np.cos(X)                  #    "cos" value of X function
S=np.sin(X)                  #    "sin" value of X function


#                        [left , bottom , width ,height]
ax= plt.axes([0.1,0.10,0.8,0.8])

# 'bs:' mentions blue color , circle
#  marker with dotted line

ax1=ax.plot(X,C,'bs:')

#   'ro-' mentions red color, circle
#    marker with solid linspace

ax2=ax.plot(X,S,'ro-')

ax.legend(labels = ('Cosine Function','Sine Funciton') ,loc ='upper left')

ax.set_title("Trigonometric Funtions")

plt.show()




plt.figure(figsize=(6,3),dpi=100,facecolor='red')
plt.subplot(1 ,1 ,1)
X=np.linspace(-np.pi,np.pi,250)                  #   np.linspace(-2,2,20)
C,S =np.cos(X),np.sin(X)
plt.plot(X,C,color="blue",linewidth=1.0 ,linestyle="dotted",alpha=1)
plt.plot(X,S,color="green",linewidth=4.0 ,linestyle="-",alpha=0.5)


plt.xlim(-4.0,4.0)                              #   setting the limit in x-axis (applying the range )
plt.xticks(np.linspace(-4,4,10))                # ('TICKS' this parameter is the list of xtick location,and an optional parametre.
                                                #    If an empty list is passed as an argument then it will removes all xticks)
                                                        
plt.ylim(-1.0,1.0)                              #   setting the limit in y-axis (applying the range )
plt.yticks(np.linspace(-1,1,15))
# plt.savefig("grapgh.jpg",dpi=70)                      #'savefig' used to save figure in memory
plt.legend(['cos','sin'],loc='lower left')

plt.show()
