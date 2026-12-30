#Q6.Accept a number from the user and check whether it is positive, negative or zero.

def Checknum(no):

    if no>0:
        print(no,"is Positive number.")
    
    elif(no<0):
        print(no,"is negative number.")
    
    else:
        print("Zero")

def main():
    value=int(input("Enter the number :"))

    Checknum(value)

if __name__=="__main__":
    main()    