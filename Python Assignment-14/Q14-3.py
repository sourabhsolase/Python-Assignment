#Q3.Write a lambda function which accept two number return the max number 

maximum=lambda a,b: a if a>b else b


def main():

    value1=int(input("Enter the first number :"))
    value2=int(input("Enter the second number :"))

    result=maximum(value1,value2)

    print("The maximum number is :",result)

if __name__=="__main__":
    main()   