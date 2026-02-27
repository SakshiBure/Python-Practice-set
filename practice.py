# 1️⃣ Print Numbers 1 to 100
# Use a loop to print numbers from 1 to 100.
# for i in range(1,101):
#     print(i)
    
    
# 2️⃣ Even Numbers
# Print all even numbers between 1 and 50.
# for i in range(1,51):
#     if i%2==0:
#         print("Even Number",i)  
    
    
# 3️⃣ Sum of First N Numbers
# Take n as input and calculate the sum of first n natural numbers.
# n=int(input("Enter Number : "))
# sum=0 

# for i in range(1,n+1):
#     sum=i+sum 
# print("Sum=",sum)


# 4️⃣ Multiplication Table
# Print the multiplication table of a given number up to 10.
# t=int(input("Enter Number : "))
# for i in range(1,11):
#     table=t*i
#     print(table)    


# 5️⃣ Factorial
# Calculate the factorial of a number using a loop.
# n=int(input("Enter Number : "))
# fact=1
# for i in range(n,0,-1):
#     fact=fact*i
# print("Factorial = ",fact)



# 6️⃣ Reverse a Number
# Reverse a number using a loop.
# Example: 1234 → 4321
# n=int(input("Enter Number = "))
# rev=0

# while n > 0:
#     digit= n % 10
#     rev=rev * 10 + digit
#     n=n//10
    
# print("Reverse no : ",rev)
    
    
 
# 7️⃣ Count Digits
# Count the number of digits in an integer.
# n=int(input("Enter Number = "))
# count=0
# while n > 0:
#     count=count+1
#     n=n//10
# print("Count of digits : ",count)    
    

# 8️⃣ Largest Element
# Find the largest element in a list without using max().
# a=[1,2,3,45,25,48,90]
# largest=a[0]

# for i in a:
#     if i>largest:
#         largest=i

# print("Largest no is : ",largest)   



# 9️⃣ Smallest Element
# Find the smallest number in a list without using min().
# a=[45,25,23,48,46,11,3,468]
# smallest=a[0]

# for i in a:
#     if smallest>i:
#      smallest=i

# print("Smallest Number",smallest)    


# 🔟 Sum of Elements
# Find the sum of all elements in a list.
# a=[12,451,23,48,76]
# sum=0
# for i in a:
#     sum=i+sum
# print(sum)    
    
    
    
    
    
# 1️⃣1️⃣ Count Even & Odd
# Count how many even and odd numbers exist in a list.
# a=[25,12,36,754,694,254,10,5,57]
# even_count=0
# odd_count=0
# for i in a:
#     if i%2==0:
#         even_count+=1
#     else:
#         odd_count+=1
# print("Count of even no : ",even_count)  
# print("Count of odd no : ",odd_count)



# 1️⃣2️⃣ Reverse a List
# Reverse a list without using built-in reverse functions.
# a=[1,25,56,78,46,79]
# rev=[]
# for i in range(len(a)-1,-1,-1):
#     rev.append(a[i])
# print("Reverse List",rev)    
 
 
    
# 1️⃣3️⃣ Remove Duplicates
# Remove duplicates from a list.
# a = [15,25,74,2,6,4,4,5,6,2,7,1,15]

# rem = []

# for i in a:
#     if i not in rem:
#         rem.append(i)

# print("Remove Duplicate list :", rem)    
        

  

# 1️⃣4️⃣ Second Largest Element
# Find the second largest number in a list.
# a = [45,25,23,48,46,11,3,468]

# largest = a[0]
# second = a[0]

# for i in a:
#     if i > largest:
#         second = largest
#         largest = i
#     elif i > second and i != largest:
#         second = i

# print("2nd Largest Number:", second)

     
     
# 1️⃣5️⃣ Swap Two Numbers
# Swap two numbers without using a third variable.
# a = 1012
# b = 2014

# a = a + b
# b = a - b
# a = a - b

# print("a =", a)
# print("b =", b)
     

# 1️⃣6️⃣ Check Prime Number
# Check whether a number is prime using operators and loops.
# n = int(input("Enter Number = "))

# if n <= 1:
#     print("Not Prime")
# else:
#     is_prime = True

#     for i in range(2, n):
#         if n % i == 0:
#             is_prime = False
#             break

#     if is_prime:
#         print("Prime Number")
#     else:
#         print("Not Prime")


# 1️⃣7️⃣ Armstrong Number
# Check if a number is an Armstrong number.
# Example: 153 → 1³ + 5³ + 3³ = 153
# n = int(input("Enter Number : "))

# temp = n
# total = 0

# while n > 0:
#     digit = n % 10
#     total = total + digit**3
#     n = n // 10

# if total == temp:
#     print("Armstrong Number")
# else:
#     print("Not Armstrong Number")
    
    
# 1️⃣8️⃣ Palindrome Number
# Check if a number is a palindrome.
# n = int(input("Enter Number : "))

# temp = n
# rev = 0

# while n > 0:
#     digit = n % 10
#     rev = rev * 10 + digit
#     n = n // 10

# if rev == temp:
#     print("Palindrome Number")
# else:
#     print("Not Palindrome")

# 1️⃣9️⃣ Simple Calculator
# Create a simple calculator using operators (+ - * / %).
# a = int(input("Enter First Number : "))
# b = int(input("Enter Second Number : "))
# op = input("Enter Operator (+ - * / %) : ")
# if op == "+":
#     print("Result =", a + b)
# elif op == "-":
#     print("Result =", a - b)
# elif op == "*":
#     print("Result =", a * b)
# elif op == "/":
#     if b != 0:
#         print("Result =", a / b)
#     else:
#         print("Cannot divide by zero")
# elif op == "%":
#     print("Result =", a % b)
# else:
#     print("Invalid Operator")


# 2️⃣0️⃣ Power Without **
# Calculate a^b without using the power operator (**).
# a = int(input("Enter base (a) : "))
# b = int(input("Enter power (b) : "))

# result = 1

# for i in range(b):
#     result = result * a

# print("Answer =", result)
    
    
    


