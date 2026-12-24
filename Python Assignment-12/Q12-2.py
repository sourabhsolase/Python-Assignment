#Q2.Write a program which accepts one number and print its factor    

def Factor(no):
    print("Factors are :")  
    for i in range(1,no+1):
        
        if(no%i==0):
            print(i)


def main():
    value=int(input("Enter the name :"))

    Factor(value)

if __name__=="__main__":
    main()
