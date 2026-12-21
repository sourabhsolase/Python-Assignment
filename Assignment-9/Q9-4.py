#Q4. Write a program which accept one number and prints cube of that number
def Cube(No):

    result=0
    result=No*No*No

    return result
    
def main():
    Value=int(input("Enter the number"))

    ans=0
    ans =Cube(Value)

    print("cube of ",Value,"is",ans)

if __name__=="__main__":
    main()    