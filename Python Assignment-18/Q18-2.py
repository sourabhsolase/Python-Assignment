#Q2.Write a program that accepts N numbers from the user, stores them in a List and returns the maximum number from that List.
def MaxNumber(numbers):
    max=numbers[0]

    for i in numbers:
        if i>max:
            max=i
    print("max number is :", max)       

def main():

    value=int(input("Enter the number of element :"))
    number=[]

    for i in range(value):
        no=int(input("enter the elements :"))
        number.append(no)

    print(list)
    MaxNumber(number)    
    
if __name__=="__main__":
    main()

