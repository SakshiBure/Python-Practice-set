# 🧠 Problem 1
# Write a program to check whether a number is even or odd.
# a=int(input("Enter No : "))
# if a%2==0:
#     print("The number is Even : ",a)
# else:
#     print("Number is Odd : ",a)    



# 🧠 Problem 2
# Write a program to check whether a number is prime or not.  
# a = int(input("Enter a number: "))
# if a <= 1:
#     print("Not a Prime Number")
# else:
#     for i in range(2, int(a**0.5) + 1):
#         if a % i == 0:
#             print("Not a Prime Number : ",a)
#             break
#     else:
#         print("Prime Number : ",a)


# 🧠 Problem 3
# Write a program to find factorial of a number.
# Example:5 → 120
# a = int(input("Enter Number : "))
# f = 1

# for i in range(1, a + 1):
#     f = f * i

# print("Factorial is :", f)


# 🧠 Problem 4 
# Write a program to print Fibonacci series up to n terms. 
# Example (n=5): 0 1 1 2 3
a=int(input("Enter Start : "))
b=int(input("Enter Number : "))
n=int(input("Enter number of terms : "))
i=1
while i<=n:
    print(a)
    b=a+b
    a=b-a 
    i=i+1










# 🧠 Problem 5
# Write a program to reverse a number.
# Example:1234 → 4321
# a = int(input("Enter a number: "))
# rev = 0

# while a > 0:
#     digit = a % 10        
#     rev = rev * 10 + digit 
#     a = a // 10         

# print("Reversed number is:", rev)




# 🧠 Problem 6
# Write a program to count number of digits in a number.
# Example:56789 → 5 digits
# a=int(input("Enter Number : "))
# count=0
# while a > 0:
#     d=a % 10
#     count=count+1
#     a=a//10
# print("Count of Digits : ",count)




# 🧠 Problem 7
# Write a program to find sum of digits.
# Example:123 → 6
# a=int(input("Enter Number : "))
# sum=0
# while a > 0:
#     d=a % 10
#     sum=sum+d
#     a=a//10
# print("Sum of Digits : ",sum)




# 🧠 Problem 8
# Write a program to check whether a number is palindrome or not.
# Example: 121 → Palindrome, 123 → Not Palindrome
# a=int(input("Enter Number : "))
# b=a
# rev = 0
# while a > 0:
#     d=a % 10
#     rev=rev*10+d
#     a=a//10
# if rev==b:
#     print("Number is Palindrome")
# else:
#     print("Number is not Palindrome")




# 🧠 Problem 9
# Write a program to find largest of three numbers.
# a=int(input("Enter 1st Number : "))
# b=int(input("Enter 2nd Number : "))
# c=int(input("Enter 3rd Number : "))
# if a > b and a > c:
#     print("The 1st(a) is greater than both numbers : ",a)
# elif b > c and b > a:
#     print("The 2nd(b) is greater than both numbers : ",b)
# else:
#     print("The 3rd(c) is greater than both numbers : ",c)




#🧠 Problem 10
# Write a program to check whether a number is Armstrong or not.
# Example: 153 → 1³ + 5³ + 3³ = 153 (Armstrong)
# a=int(input("Enter Number : "))
# b=0
# c=a
# sum=0
# while a > 0:
#     d=a % 10
#     b=d **3
#     sum=sum+b
#     a=a//10
# if sum == c:
#     print("Number is Armstrong")
# else:
#     print("Number is not Armstrong")    

