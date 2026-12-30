#Q3. Write a program that accepts N numbers from the user, stores them in a List and returns the minimum number from that List.

def Minimum(number):
    min=number[0]

    for i in number:
        if i< min:
            min=i

    print("Minimum number is :",min)        

def main():
    
    value=int(input("Enter the number of element"))
    
    number=[]

    for i in range(value):

        no=int(input("enter the elements :"))
        number.append(no)

    print(number)
    Minimum(number)
if __name__=="__main__":
    main()    

