
#Q6.Write a lambda function using reduce()which accepts a list of numbers and return the Minimum number of  list
from functools import reduce
Minimum=lambda no1,no2:no1 if no1 < no2 else no2


def main():

    size=int(input("Enter the number of elements :"))

    data=[]
    for i in range(size):
        value=int(input("Enter the elemets"))
        data.append(value)

    result=int(reduce(Minimum,data))

    print("Given list of numbers :",data)
    print("Minimum number from  given Numbers",result)   

if __name__=="__main__":
    main()