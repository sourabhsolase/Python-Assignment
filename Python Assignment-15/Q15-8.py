
#Q3.Write a lambda function using filter()which accepts a list of numbers and return the list number which is divisble by 3 and 5   

DivisibleBy3And5=lambda no:no%3==0 and no%5==0


def main():

    size=int(input("Enter the number of elements :"))

    data=[]
    for i in range(size):
        value=int(input("Enter the elemets"))
        data.append(value)

    result=list(filter(DivisibleBy3And5,data))

    print("Given list of numbers :",data)
    print("list of Divisible By 3 And 5 Numbers from given Numbers",result)   

if __name__=="__main__":
    main()