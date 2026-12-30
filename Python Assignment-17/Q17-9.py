
#Q9.Write a program which accepts a number from the user and returns the number of digits in that number.
def Display(no):

    count=0
    
    while(no>0):

            no=no //10

            count=count+1
    print(count)

def main():
    
    value=int(input('Enter the name :'))
    
    Display(value)

if __name__=="__main__":
    main()