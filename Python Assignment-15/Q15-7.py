
#Q7.Write a lambda function using filter() which accepts a list of String and return the list of string having length greater than 5



def main():

    size=(input("Enter the number of elements :"))

    data=[]
    for i in range(size):
        value=int(input("Enter the elemets"))
        data.append(value)

    result=int(reduce(Minimum,data))

    print("Given list of numbers :",data)
    print("Minimum number from  given Numbers",result)   

if __name__=="__main__":
    main()