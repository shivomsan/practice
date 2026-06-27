import numpy as np

import colorama 
from colorama import Fore
from numpy import random as rand             #import colorama 
                                       #from colorama import Fore (for changing the color of the text) \\\\\\ eq.1

b=np.array([1,2,3,4])
c=np.array([5,6,7,8])

#1.                              Arithmatic operations 

print("Arithmatic operations:     \n")
print(b+c)
print(b-c)
print(b*c)
print(b/c)
print(b//c)
print(b**c)

#2.                             Inserting Elements in array

print(''''Fore.RED +''' "Inserting Elements in array are:    \n" )    # print(Fore.RED + "    " )  \\\\\\\\\\eq.2
print(c)
print(c[3])
print(c[1:4])
x=np.append(c,[6,7,8,9,10,11,12])
print(x)                             #\33[1;35m /n(For changing the color of the text) 
print(x[6])
print(x[3:8])

#3.                             Another way to create array

mat=([[1,2,3,4,5,6],[7,8,9,10,11,12],[12,13,45,45,64,52]])
print(np.array(mat))


x=np.arange(1,51,3)                     #array starting form 1 with the gap of 3 uptill 50
print("array starting form 1 with the gap of 3 uptill 50     \n",x)



#4.                                    zero array

x=np.zeros((8,9),dtype="int")
print("Array with all Zero    \n",x)


#5.                                     Ones array

x=np.ones((8,9), dtype="double")
print("Array with all Ones array   \n", x)


#6.                                   Diagnal value array

x=np.eye(8,9,dtype="int")*89
print("The Diagnalised array is   \n" , x)


#7.                                      Random Array

x=np.random.rand(5,5)                        
print("Random 2D array with 5 rows  and 5 columns:  \n",x)


x=np.random.rand(4,5,3)
print("Random 3D array with 5 rows  and 5 columns:  \n",x)


x=np.random.randint(10,20)
print("randint   \n",x)


x=np.random.randint(50,100,size=(3,3))                                   #matrics
print(" 3*3 array Range btw 50-100 \n",x)


x=np.random.randint(50,100,25) #(START,END,NUMBER OF ELEMENTS)
print(x)
print(x.shape)

a=np.random.randint(50,100,25)
print(a)
print(a.min())
print(a.max())
print("index number of the minimum value",a.argmin())                            #index number of thr minimum value
print("index number of the maximum value",a.argmax())                            #index number of the maximum value


a1=np.array(mat)
print(a1.shape)


print(np.arange(100).reshape(20,5))      #returns an array of same data with different values
print('dimension :',a1.ndim)


b=np.arange(0,10)
s=np.append(b,[20,30,40,50])                  # inserting the value in the array
print(s)
print(np.delete(s,10))                        # Deleting the value in the array    (array name,position of array)



#                                     ARITHMATIC OPERATIONS 


l1=np.array([4,6,22,44,55,66,77])

print(l1)
print(np.sqrt(l1))
print(np.exp(l1))
print(np.mean(l1))
print(np.median(l1))
print(np.sin(l1))
print(np.cos(l1))
print(np.std(l1))
print(np.var(l1))
print(np.log(l1))
print(np.average(l1))


#                                     ARITHMATIC OPERATIONS BTW TWO ARRAYS


l2=np.array([2,3,5,3,6,2,3])
print(l1)
print(l2)
print(l1+l2)
print(l1-l2)
print(l1*l2)
print(l1/l2)
print(l1**l2)


#                                       Indexing and Slicing the array 

print(l2[4])
n=np.arange(50,150)                     # "ARANGE" is used to create an array from (frst elemnt , last element ,  gAP btw the elements of the array)
print(n)

#                                        for inedxing the elemnts
print(n[3])
print(n[55])
print(n[66])
print(n[25])
print(n[84])
print(n[64])

#  for slicing the elements                (array_name[frst elemnt, last elemnt)

print(n[42:96])
print(n[63:69])
print(n[42:55])
print(n[25:96])
print(n[55:16])                   #          When the .... "frst_elemnt < last_elemnt".... it shows a empty array
print(n[2:1])                     #          When the .... "frst_elemnt < last_elemnt".... it shows a empty array
print(n[55:85])





#                                           OPERATIONS OPERATIONS

import numpy as np
a=np.array([(7,8,9),(10,11,12)])
b=np.array([(11,12,13),(17,15,14)])
print(b)
print("sum btw row   \n" ,b.sum(axis=0))
print("sum btw col   \n" ,b.sum(axis=1))
print("sum of 'a' and 'b' \n",a+b)

print("find maximum value of array column-wise   \n",b.max(axis=1))             # find maximum value of array column-wise
print("find maximum value of array row-wise   \n",b.max(axis=0))             # find maximum value of array row-wise
print("find minimum value of array column-wise   \n",b.min(axis=1))             # find minimum value of array column-wise
print("find minimum value of array row-wise   \n",b.min(axis=0)) 


#                     Stack: LIFO    ;     Queue: FIFO 

print(a,b)
print("Vstack:  \n" ,np.vstack((a,b)))             #VErtical stack
print("Hstack:   \n" ,np.hstack((a,b)))             #horizontal stack
print(a.ravel())


s=np.array([1,2,3,4,5,1,5,2,1,4,2,5,1,8,4,6,7,8,9,10,11,12])
print(np.unique(s))
count=np.unique(s,return_counts=True)     # Count the Repeated value   
print("Repeated value  \n",count)


 






