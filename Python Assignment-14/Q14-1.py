
#Q1.Write a lambda function which accept one number return the square of that number

Square=lambda no:no*no


def main():
    value=int(input("ENter the number :"))

    ans = Square(value)

    print("Square of given number is :", ans)

if __name__=="__main__":
    main()