#Q2.Write a lambda function which accept one number return the cube of that number


Cube =lambda no: no*no*no


def main():

    Value=int(input("Enter the number :"))

    ans=Cube(Value)

    print("Cube of given number is :",ans) 

if __name__=="__main__":
    main()