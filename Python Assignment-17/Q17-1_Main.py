#Q1.Create a module named Arithmetic containing four functions:
   
import Arithmetic

def main():
    value1=int(input("Enter the First number"))
    value2=int(input("Enter the Second number"))    
    
    ret= Arithmetic.Add(value1,value2)
    print("Addition is:",ret)

    ret= Arithmetic.SUb(value1,value2)
    print("Substraction is:",ret)

    ret=Arithmetic.Mult(value1,value2)
    print("Multiplication  is:",ret)
    
    ret=Arithmetic.Div(value1,value2)
    print("Division is:",ret)   

if __name__=="__main__":
   main()