
#Q1.Write a Python program that contains one lambda function which accepts one parameter and returns its power of two.
Power= lambda x:2**x

def main():

    value = int(input("Enter a number: "))
    ans=Power(value) 
    print("Power of two is:",ans)

if __name__=="__main__":
    main()    