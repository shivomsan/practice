

# import time
# start = time.perf_counter()

# # # using walrus function
# # # for i in range(1, 51):
# # #     # Check if i is a multiple of 5 using the walrus operator
# # #     if (is_multiple := i % 5 == 0):
# # #         print("Shivom")
# # #     else:
# # #         print(i)   

# # for i in range(1, 51):
# #     if (i % 5 == 0):
# #         print("Shivom")
# #     else:
# #         print(i)  

# from functools import lru_cache

# @lru_cache(maxsize=None)
n=int(input(" Enter the Integer : "))

def fib_series(n):
    a , b = 0,1
    c = 0
    if n<=0:
        print("enter a positive number")
    elif n==1:
        print(a)
    else:
        while c <n:
            print(a , end= ',')
            last = a+b
            a = b
            b= last
            c += 1
print(fib_series(n))
            



def fib_value(n):
    if n<=0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib_value(n-1)+fib_value(n-2)
print( f"\n The value of {n} is {(fib_value(n))}")


# end = time.perf_counter()
# print(f"Execution time: {end - start} seconds")   