#Q3.Create a function named Add() which accepts two numbers from the user and returns their addition.

def Add(no1,no2):

    sum=no1+no2
    return sum
def main():

    value1=int(input("Enter the first number"))
    value2=int(input("Enter the Second number"))

    result=Add(value1,value2)
    print("Addtion is :",result)
if __name__=="__main__":
    main()    