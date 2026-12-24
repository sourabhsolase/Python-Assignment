#Q3. Write a program which accept one number and print sum of digit.

def SumDigit(no):

    sum=0

    while no>0:
        digit=no%10
        sum=sum+digit
        no=no//10
    return sum

def main():
    value=int(input("Enter the number :"))

    ans=SumDigit(value)

    print("Sum of all digit :", ans)

if __name__=="__main__":
    main()    