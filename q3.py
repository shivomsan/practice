def count(list ,x):
    count= 0
    for element in list:
      if(element == x):
        count = count + 1
    return count      

list = [1,2,3,4,1,2,3,4,1,1,1,1,5,6,7]
x = 1
print('{} has occured {} times' .format(x, count(list ,x)))