#Q2.Write a progrsm which contain one function chkGreater() 
# that accepts two numbers and print the greater number.

def chkGreater(no1,no2):

    if no1>no2:
        print(no1,"Is greater Number")
    elif no2>no1:
        print(no2," is greater number")
    else:
        print(no1,"and",no2,"both number are equal")    


def main():
    value1 =int(input("enter the First numner"))
    value2 =int(input("enter the Second numner"))

    chkGreater(value1,value2)

if __name__=="__main__":
    main()   