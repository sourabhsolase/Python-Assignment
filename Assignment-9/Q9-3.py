#Q3. Write a program which accept one number and print squre of that number

def Square(No):
    result=0
    result=No*No

    return result

def main():
    value=int(input("Enter the number"))

    ans=0
    ans=Square(value)

    print("Square of", value ,"is", ans)

if __name__=="__main__":
    main()