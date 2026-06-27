# array =[88,99,6726,7627272,2872828]
import numpy as np

text = input("enter the integer")

input_list = list(map(int, text.split()))
array = np.array(input_list)


largest = array[0]


for num in array:
    if num>largest:
        largest=num
print(largest)


#   dry run
# largest = 10

# 5 > 10 ? No

# 30 > 10 ? Yes
# largest = 30

# 15 > 30 ? No