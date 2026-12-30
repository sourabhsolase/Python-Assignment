
#Q8.Accept a number from the user and print that number of * symbols on the screen.
def Display(no):

    for i in range(no):
        print("*",end= " ")
        
def main():
    value=int(input("enter the number :"))

    Display(value)

if __name__=="__main__":
    main()