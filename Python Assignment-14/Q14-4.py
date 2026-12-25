#Q4. Write a lambda function which accept two number return the minimum number    

minimum=lambda a,b: a if a<b else b


def main():

    value1 = int(input("Enter the first number: "))
    value2=int(input("Enter the second number :"))

    ans=minimum(value1,value2)
    
    print("Minimum number is :",ans)
if __name__ == "__main__":
    main()
