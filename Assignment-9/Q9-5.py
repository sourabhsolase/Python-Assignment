#Q5.Write  a program which accepts one number and 
# check whether it is divisible by 3 and 5   

def Division(no):
    if no%3==0 and no%5==0:
        print(no, "is Divisible by 3 and 5")
    else:
        print(no, "is not Divisible by 3 and 5")    


def main():
    value=int(input("Enter the number :"))
   
    Division(value)

if __name__=="__main__":
    main()    