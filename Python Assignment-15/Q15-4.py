
#Q4.Write a lambda function using reduce()which accepts a list of numbers and return the addition of  list
from functools import reduce
Addition=lambda no1,no2:no1+no2


def main():

    size=int(input("Enter the number of elements :"))

    data=[]
    for i in range(size):
        value=int(input("Enter the elemets"))
        data.append(value)

    result=int(reduce(Addition,data))

    print("Given list of numbers :",data)
    print("Addition of  given Numbers",result)   

if __name__=="__main__":
    main()