#Q5.Write a program which accept marks and display the grade
def Grade(no):

  if no>=70:
     print("Distinction")
  elif no>=60:

    print("First class")
  elif no>=50:
   
    print("Second class")
  else:
   
    print("Fail")       

def main():

    marks=int(input("Enter the marks :"))

    Grade(marks)

if __name__=="__main__":
    main()
       