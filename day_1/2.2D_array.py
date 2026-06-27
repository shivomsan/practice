import numpy as np

matrix = []
row = int(input("Number of rows: "))
col = int(input("Number of columns: "))

for  i in  range(row):
    a=[]
    for i in range(col):
        val=int(input("Enter Number :"))
        a.append(val)
    matrix.append(a)
arr =np.array(matrix)
for i in range(row):
    for j in range(col):
       print(arr[i][j],end="   ")
    print()
    
    
    

