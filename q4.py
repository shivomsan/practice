lst1 =[1,2,3,4,5,6,7,5,2,5,6]
lst2 =[69,55,66,55,44,22,333,88,555]

for i in lst1:
    if lst1.index(i)%2 != 0:
        print("even number is " , i)
for i in lst2:
    if lst2.index(i)%2 != 0:
        print("odd number is" , i)
