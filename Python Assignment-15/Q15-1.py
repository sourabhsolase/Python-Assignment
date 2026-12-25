
#Q1.Write a lambda function using map()which accepts a list of numbers and return the list of squres of each number 

Square=lambda no:no*no


def main():

    size=int(input("Enter the number of elements :"))

    data=[]
    for i in range(size):
        value=int(input("Enter the elemets"))
        data.append(value)

    result=list(map(Square,data))

    print("Given list of numbers :",data)
    print("list of squres of each given number",result)   

if __name__=="__main__":
    main()