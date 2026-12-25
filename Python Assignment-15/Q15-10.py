#Q10..Write a lambda function using filter()which accepts a list of numbers and return the count of even numbers
Evencount =lambda no:no%2==0


def main():

    size=int(input("Enter the number of elements :"))

    data=[]
    for i in range(size):
        value=int(input("Enter the elemets"))
        data.append(value)

    result=list(filter(Evencount,data))

    print("Given list of numbers :",data)
    print("list of Even Numbers from given Numbers",result)
    print("Count of Even Numbers:", len(result))
   
if __name__=="__main__": 
    main()
       