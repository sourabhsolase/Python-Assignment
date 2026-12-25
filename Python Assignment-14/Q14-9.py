#Q9.Write a lambda function which accept two number return Multiplication

Multiplication=lambda a,b: a*b

def main():

  value1=int(input("ENter the first number :"))
  value2=int(input("ENter the second number :"))

  ans=Multiplication(value1,value2)   
  print("Multiplication is ",ans)

if __name__=="__main__":
    main()
       