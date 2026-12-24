#Q4. Write a program which accept one number and prints reverse of that number

def Reverse(no):
    rev=0

    while no>0:
        digit=no%10
        rev=rev*10+digit
        no=no//10
        
    print("Reverse number is :", rev)    

def main():
    value=int(input("Enter the number :"))

    Reverse(value)

if __name__=="__main__":
    main()