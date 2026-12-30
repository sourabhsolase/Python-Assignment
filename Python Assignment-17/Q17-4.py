#Q4.Write a program which accepts one number from the user and returns the addition of its factors.

def Display(no):
    
    sum=0
    for i in range(1,no):
        if (no%i)==0:
            sum=sum+i

    print(sum)        
    
def main():
    value=int(input("Enter the number :"))

    Display(value)
    
if __name__=="__main__":
    main()    