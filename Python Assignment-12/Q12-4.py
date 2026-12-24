#Q4. Write a program which accept one number and print that many numbers starting from 1

def StartingFromone(no):
    for i in range(1,no+1):
        print(i)

def main():

    value=int(input("Enter the value :"))

    StartingFromone(value)

if __name__=="__main__":
    main()
