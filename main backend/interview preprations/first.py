#1Question: Write a function to find the maximum and minimum values in an array of integers.

# def find_max_min(arr):
#     max_value = arr[0]
#     min_value = arr[0]
#     for i in arr:
#         if i < min_value:
#             min_value = i
       
#         if i > max_value:
#             max_value = i
            
            
            

            
#     print(f"Maximum: {max_value}, Minimum: {min_value}")
    
# arr = [3, 5, 1, 8, 4]
# find_max_min(arr)
  
  
  
  
  
  
#2 Write a program that reverses a given string without using built-in functions.




# def reverse_string(s):
#     reversed_str = ''
#     for i in s:
#         reversed_str = i + reversed_str
        
#     return reversed_str

# # Example usage
# s = "hello"
# print(reverse_string(s))  # Output: "olleh"







#3 Write a recursive function to calculate the factorial of a given number.



# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)

# a = factorial(5)
# print(a)  


#output =  5 * 4 * 3 * 2 * 1 * 1 = 120//




# 4 Write a function that checks if a given string is a palindrome.

# s = input('enetr value :')
# revers = s[::-1]

# if(s == revers):
#     print(True)
# else:
#     print(False)



# 5 Question: Write a program to print the Fibonacci series up to a specified number n.


# limt = int(input('enter a number:-'))


# f = 0
# s = 1
# print(f'{f}\n{s}') 
# for i in range(3,limt+1):
    
#     ans  = f + s
#     print(ans)
#     f = s
#     s = ans
    
# Output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]






#Question: Implement a basic sorting algorithm (like Bubble Sort) to sort an array of integers.



# s = [10,20,8,0,485,11]


# for i in range (len(s)):
#     for j in range((len(s)-i-1)):
#         if s[j] < s[j+1]:
#             temp = s[j]
#             s[j] = s[j+1]
#             s[j+1]=temp
# print(s)





#7. Basic Data Structures
#Question: Write a function that uses a stack to check for balanced parentheses in a string.




# def is_balanced(s):
#     stack = []
#     parens = {'(': ')', '{': '}', '[': ']'}
#     for char in s:
#         if char in parens:
#             stack.append(char)
#         elif char in parens.values():
#             if not stack or parens[stack.pop()] != char:
#                 return False
#     return len(stack) == 0

# # Example usage
# print(is_balanced("{[()]}"))  # Output: True
# print(is_balanced("{[(])}"))  # Output: False





#8. Prime Number Check
#Question: Write a program that checks if a given number is prime.




def is_prime(n):
    if n <= 1:
        print('it is not prime')
    for i in range(2,n-1):
        if n % i == 0:
            print("it is prime")
    print("it is prime")


is_prime(5)



