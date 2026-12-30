
#Q1.Write a program that accepts N numbers from the user, stores them in a List and returns the addition of all elements.


def Addition (numbers):
    add=0
    for i in numbers:
        add=add + i

    return add
    
def main():
    
    value=int(input("Enter the number of element:"))    

    number=[]
    for i in range(value):
        no=int(input("ENter the numbers  :"))
        number.append(no)    
    print(number)

    ret= Addition(number)
    print("Addition of given list is",ret)
if __name__=="__main__":
    main()
