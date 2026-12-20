#Q2.Difference between function with parameters and funcation without parameters

#ans. A function withparamters accespt value fromthe user or calling statmet.
#A function without parameters does not accept any value

def display(no1,no2):

 print("inside display function with parameters no1 and no2")

 result=no1+no2
 return result
def display2():
 
 print("inside display2 function with no parameters")
  
def main():
    value1=int(input("enter first number:"))
    value2=int(input("enter second number:"))
  
    ans=display(value1,value2)
    
    print("addition is :",ans)
    display2()

if __name__=="__main__":
    main()
