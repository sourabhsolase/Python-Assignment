#Diifference between print and retun.

#Ans.print is used to display the output on the console, while return is used to send a value back from a function to the caller.
#  When a function uses return, it can be assigned to a variable or used in expressions,
#  whereas print simply outputs the value and does not affect the flow of the program.


def Addition(a,b):
    print("inside Addition function with return function")
    result=a+b
    return result

def multiplication():
    a=int(input("enter first number for multiplication:"))
    b=int(input("enter second numberfor multiplication:"))
    print("inside multiplication function with print  function")
    print(a*b)

def main():
    value1=int(input("enter first number:"))
    value2=int(input("enter second number:"))
    ans=Addition(value1,value2)
    print("addition is :",ans)
    multiplication()

if __name__=="__main__":
    main()