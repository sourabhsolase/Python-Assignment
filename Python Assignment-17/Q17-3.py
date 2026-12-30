#Q2.Write a program which accepts one number from the user and returns its factorial.

def Factorial(no):
   fact=1
   for i in range(1,no+1):
        fact=fact*i

   return fact        
def main():

    value=int(input("Enter the number :"))

    ret =Factorial(value)

    print("factorial of",value,"is :",ret)


if __name__=="__main__":

    main()