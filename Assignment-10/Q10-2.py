#Q2.Write a program which accepts one numner and prints sum of first N natrual numbers. 

def Natural(no):
    
    result=0
    for i in range(1,no+1):
        result=result+i

    return result

def main():
    value=int(input("Enter the number :"))

    ans=Natural(value)
    print("Sum of natural is :", ans)

if __name__=="__main__":
    main()
