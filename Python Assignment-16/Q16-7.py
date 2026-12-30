
#Q7.Create a function that accepts one number and returns True if the number is divisible by 5; otherwise returns False.

def CheckDiv(no):

    if(no%5==0):
      return  True
    else:
        return False
def main():
    value=int(input("Enter the number :"))

    result=CheckDiv(value)    
    print(result)
    
if __name__=="__main__":

    main()
    