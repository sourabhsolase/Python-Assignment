# Q.6 Write a program that accepts two numbers from the user and prints 
# their addition,subtraction,multiplication and division

a=int(input("Enter the first number : " ))

b=int(input("Enter second number : "))

print("Addition is : ",a+b)

print("Subtraction is : ",a-b)

print("Multiplication is : ",a*b)

if b!=0:
 print("Division is : ",a/b)
else:
  print("Division is not possible by zero") 