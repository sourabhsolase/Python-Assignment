#Q4. Write a program which accept one number and prints all even numbers till that number   

def Even(no):
    for i in range(1,no+1):
        if i %2==0:
            print(i)

    
def main():
    value=int(input("Enter the number :"))

    Even(value)

if __name__=="__main__":
    main()
