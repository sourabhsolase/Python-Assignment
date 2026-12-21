
#Q1.Write a program which accepts one number and prints multiplication table of that number  

def Table(no):

    for i in range(1,11):
        
        print(no,"X",i,"=",no*i)


def main():

    value=int(input("Enter the number :"))

    Table(value)

if __name__=="__main__":
    main()