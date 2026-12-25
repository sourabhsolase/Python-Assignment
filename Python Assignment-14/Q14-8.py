#Q8.Write a lambda function which accept two number return addition 

Addition=lambda a,b: a+b

def main():

  value1=int(input("ENter the first number :"))
  value2=int(input("ENter the second number :"))

  ans=Addition(value1,value2)   
  print("additon is ",ans)

if __name__=="__main__":
    main()
       