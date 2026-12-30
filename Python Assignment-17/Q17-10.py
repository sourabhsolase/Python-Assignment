#Q10.Write a program which accepts a number from the user and returns the addition of digits in that number.

def Display(no):
    sum=0
    
    strno=str(no)

    for i in strno:
            sum=sum+int(i)

    print(sum)

def main():
    
    value=int(input('Enter the name :'))
    
    Display(value)

if __name__=="__main__":
    main()