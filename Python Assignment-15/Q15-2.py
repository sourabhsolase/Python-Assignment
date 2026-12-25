
#Q2.Write a lambda function using filter()which accepts a list of numbers and return the list of Even  numbers 

Even =lambda no:no%2==0


def main():

    size=int(input("Enter the number of elements :"))

    data=[]
    for i in range(size):
        value=int(input("Enter the elemets"))
        data.append(value)

    result=list(filter(Even,data))

    print("Given list of numbers :",data)
    print("list of Even Numbers from given Numbers",result)   

if __name__=="__main__":
    main()