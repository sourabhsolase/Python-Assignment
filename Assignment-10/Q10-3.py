#Q3. Write a program which accept one number and print fatorial of that numbers
def factorial(no):
    fact=1
    for i in range(1,no+1):
            fact=fact*i

    return fact
def main():
    value=int(input("Enter the number :"))

    ans=factorial(value)

    print("Factorial of ",value,"is", ans)

if __name__=="__main__":
    main()