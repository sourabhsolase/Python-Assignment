
#Q3.Write a lambda function using filter()which accepts a list of numbers and return the list of Odd  numbers 

Odd =lambda no:no%2==1


def main():

    size=int(input("Enter the number of elements :"))

    data=[]
    for i in range(size):
        value=int(input("Enter the elemets"))
        data.append(value)

    result=list(filter(Odd,data))

    print("Given list of numbers :",data)
    print("list of Odd Numbers from given Numbers",result)   

if __name__=="__main__":
    main()