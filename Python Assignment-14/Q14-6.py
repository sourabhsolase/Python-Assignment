#Q5.Write a lambda function which accept one number return true if number is Odd or false 

IsOdd=lambda a:  a%2==1 

def main():

  value=int(input("ENter the number :"))

  ans=IsOdd(value)   
  print(ans)

if __name__=="__main__":
    main()
       