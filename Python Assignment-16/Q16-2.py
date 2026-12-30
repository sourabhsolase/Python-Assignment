#Q2.Create a function named ChkNum() which accepts one number. If the number is even, display "Even number"; otherwise display "Odd number".

def ChkNum(no):

    if (no%2==0):
        print(no,"is Even number")
    else:
        print(no,"is Odd number")    

def main():
    value =int(input("enter the number"))

    ChkNum(value)

if __name__=="__main__":
    main()    