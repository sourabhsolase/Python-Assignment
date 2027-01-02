#Q2.Write a Python program that contains one lambda function which accepts two parameters and returns their multiplication.

multiply=lambda x,y:x*y


def main():
    value1=int(input("Enter first number: "))
    value2=int(input("Enter second number: "))
    
    result = multiply(value1, value2)
    print("Multiplication of two numbers is:", result)

if __name__ == "__main__":
    main()