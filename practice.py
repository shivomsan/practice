# s= input("Enter the Sentence : ")

# s = ''.join(char.lower() for char in s )

# count = sum(1 for c in s if c in "aeiou")
# print(count)












#factorial
# 
# n = int(input(" enter :"))

# def factorial(n):
#     if n == 0 :
#         return 1
#     return n * factorial(n-1)
# print(factorial(n))








# add two sum


# def twosum(nums,target):
#     hashmap = {}

#     for i,nums in enumerate(nums):
#         diff = target - nums
#         if diff in hashmap:
#             return(hashmap[diff],i)
#         hashmap[nums] = i
# print(twosum([44,22,33,6,1],55))




# find the duplicates in the array


# nums = [1,1,2,3,4,5,6,4,3,54,5,6,4,3,4,5,4,3]

# seen = set()
# duplicate = set()

# for num in nums:
#     if num in seen:
#         duplicate.add(num)
#     else:
#         seen.add(num)
# print(list(duplicate))
# print(len(duplicate))



# print the zeros in the end of the array


# arr = [0,1,0,3,12]

# res = [x for x in arr if x != 0]

# res.extend([0]*(len(arr)-len(res)))

# print(res)



# KADANE ALGORITHM

# def kadane(arr):
#     if not arr:
#         return 0
    
#     max_so_far=arr[0]
#     current_max=arr[0]

#     for num in arr[1:]:
#         current_max=max(num,current_max+num)
#         max_so_far=max(max_so_far,current_max)
#     return max_so_far
# nums = [-1,3,1,3,4,5,53,-3,3]
# print(kadane(nums))


# def productExceptSelf(nums):

#     n = len(nums)

#     answer = [1]*n

#     prefix = 1

#     for i in range(n):
#         answer[i] = prefix
#         prefix *= nums[i]

#     suffix = 1

#     for i in range(n-1,-1,-1):
#         answer[i] *= suffix
#         suffix *= nums[i]

#     return answer
# nums=[1,2,3,4,45,5,4,3,3,2,2]
# print(productExceptSelf(nums))


# from functools import lru_cache

# @lru_cache()
# def fib(n):
#     if n < 2:
#         return n
#     return fib(n - 1) + fib(n - 2)

# print(fib(10)) 

arr = [1,2,3,4,5,6]

left = 0
right = len(arr)-1

while left<right:
    arr[left],arr[right]=arr[right],arr[left]

    left+=1
    right-=1

print("Reverserd array is ",arr)



def secondLargest(arr):

    first = second = float('-inf')

    for num in arr:

        if num > first:

            second = first
            first = num

        elif num > second and num != first:

            second = num

    return second

print(secondLargest([12,45,7,89,56]))

