#Q10.Write a lambda function which accept Three number returnmaximum number 

Max=lambda no1,no2,no3:no1 if no1 > no2 and no1 > no3 else no2 if no2 > no3 else no3

def main():

  value1=int(input("ENter the first number :"))
  value2=int(input("ENter the second number :"))
  value3=int(input("ENter the Third number :"))

  ans=Max(value1,value2,value3)  

  print("Max number is ",ans)

if __name__=="__main__":
    main()
       