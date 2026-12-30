#Q5.Write a program which accepts one number from the user and checks whether the number is prime or not.

def Display(no):

    if no<=1:
        return False
    for i in range(2,no):
        if(no%i)==0:
            return False
    return True
def main():
    value=int(input("Enter the number"))
    ret=Display(value)
    if ret == True:
        print("number is prime")
    else:
        print("number is not prime")    
if __name__=="__main__":
    main()   