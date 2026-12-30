#Q4. Write a program that accepts N numbers from the user, stores them in a List, and returns the frequency of a particular number from the List.

def Search(Numbers,looklingfor):
    count=0
    for i in Numbers:
        if i==looklingfor:
            count=count+1
            
    print(looklingfor,"is coming : ",count ,"times")        

def main():
    value=int(input("Enter the number element :"))
    number=[]
    

    for i in range(value):
        no=int(input("enter the elemets :"))
        number.append(no)
    print(number)
    find=int(input("enter the Number which need to find :"))
    Search(number,find)    


if __name__=="__main__":
    main()

