#Q7.Write a lambda function which accept one number return true if number is divisible by 5 or false 

IsDivisibleby5=lambda a:  a%5==0

def main():

  value=int(input("ENter the number :"))

  ans=IsDivisibleby5(value)   
  print(ans)

if __name__=="__main__":
    main()
       