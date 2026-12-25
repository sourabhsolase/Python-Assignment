#Q5.Write a lambda function which accept one number return true if number is even or false 

IsEven=lambda a:  a%2==0  

def main():

  value=int(input("ENter the number :"))

  ans=IsEven(value)   
  print(ans)

if __name__=="__main__":
    main()
       