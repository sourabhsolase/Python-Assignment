#Q5.Write a program that accepts N numbers from the user, stores them in a List and returns the addition of all prime numbers from that List.
def Checkprime(no):

    if no<=1:
        return False

    for i in range(2,no):
        if no%i==0:
            return False
    return True


def PrimeAddition(numbers):

    add=0
    for i in numbers:
        if Checkprime(i):
            add=add+(i)
    return add        

def main():
    value=int(input("Enter the number of element"))
    number=[]
    for i in range(value):
        no=int(input("enter the elements"))
        number.append(no)

    print("Given list is :",number)
    ret=PrimeAddition(number)

    print("Additoon of prime number is :",ret)

if __name__=="__main__":
    main()
       