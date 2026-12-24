#Q2.Write a program which accepts one number and print count of digitin that number.
 
def CountDigit(no):
    count=0

    while no>0:
        no=no//10
        count=count+1

    print("Number of digits are :",count) 

def main():
    value=int(input("Enter the number :"))

    CountDigit(value)
if __name__=="__main__":

    main()    