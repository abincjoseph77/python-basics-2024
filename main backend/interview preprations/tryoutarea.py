#1

# arr = [4,8,10,1,5]

# def big_vs_small(arr):
#     small = arr[0]
#     big = arr[0]
    
#     for i in arr:
#         if i < small:
#             small = i
        
#         if i > big:
#             big = i
            
#     print(f" big value is:-> {big}\nsmall value is-> {small}")

# big_vs_small(arr)




#2 

# s = 'hello'

# def reverce(s):
#     mt = ''
#     for i in s:
#         mt = i + mt
#     print(mt)
    
# reverce(s)




#3 recruction


# def fact(n):
#     if n == 0 | n == 1:
#         return 1
#     else:
#         return n * fact(n-1)


# a = fact(5)
# print(a)


# palingtrom

# s = input('eneter a value:->')

# rev = s[::-1]

# if ( s == rev):
#     print(True)
# else:
#     print(False)



#5 Question: Write a program to print the Fibonacci series up to a specified number n.


# limit = int(input('enter limit:->'))

# f = 0
# s = 1
# print(f"{f}\n{s}")

# for i in range(3,limit+1):
#     ans = f + s
#     f = s
#     s = ans 
#     print(ans)


#using temp buble
# s = [3,0,10,1,20]


# for i in range(len(s)):
#     for j in range(len(s)-i-1):
#     # for(j=0,j<s-i-1,j++):
#         if s[j]>s[j+1]:
#             temp = s[j]
#             s[j]=s[j+1]
#             s[j+1]=temp
#             #i=0,1j [0,3,10,1,20]
#             #i=0,3j [0,3,1,10,20] pass 1st final
#             #i=1,2j [0,1,3,10,20] pass 2nd array sort over           
# print(s)



#without temp
# s = [0,10,2,8,74,80]


# for i in range(len(s)):
#     for j in range(len(s)-i-1):
#         if s[j]>s[j+1]:
#             s[j],s[j+1]=s[j+1],s[j]
# print(s)






# def is_prime(n):
#     if n <= 1:
#         print('it is not aprime number')
#     for i in (2,n-1):
#         if n % i == 0:
#             print('it is not prime number')
#     print('it is prime number')

# is_prime(5)





# s = [0,10,2,8,80,10,2,8,74,80]
# s1 = []

# for i in s:
#     if i not in s1:
#         s1.append(i)
#     else:
#         print(i)
        




    # leep year


a = int(input("enter a year: "))

if a % 4 == 0:
    if a % 100 == 0:
        if a % 400 == 0:
            print(" is a leap year")
        else:
            print(" is a leap year")
    else:
        print("is a leap year")
else:
    print(" is not a leap year")