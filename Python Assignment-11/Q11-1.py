
#Q1.Write a program which accepts one number andcheck whether it is prime number or not
def Checkprime(no):
    count=0
    for i in range(1,no+1):
        if no%i==0:
            count=count+1

    if count==2:
        print(no, "is prime number")
    else:
        print(no, "is not prime number")            

def main():
    value=int(input("Enter the number :"))
    Checkprime(value)
    
if __name__=="__main__":

    main()
