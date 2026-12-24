#Q3. Write a program which accept one number and check whether it is an perfect number or not

def CheckPerfect(no):

    add=0
    for i in range(1,no):
        if (no%i==0):
            add=add+i
    if (add==no):
        print("Number is perfect ")
    else:
        print("Number is not perfect ")    

def main():
    
    value=int(input("Enter the number :"))

    CheckPerfect(value)

if __name__=="__main__":
    main()    