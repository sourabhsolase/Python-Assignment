#Q5.Write a program which accept one number and print that many number is reverse order

def StartingFromone(no):
    for i in range(no,0,-1):
        print(i)

def main():

    value=int(input("Enter the value :"))

    StartingFromone(value)

if __name__=="__main__":
    main()