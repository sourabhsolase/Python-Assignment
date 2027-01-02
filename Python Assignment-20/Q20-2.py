#Q2.Find Even and Odd Factors Using Threads
#Design a Python application that creates two threads named EvenFactor and OddFactor.

#Both threads should accept one integer number as a parameter.

#EvenFactor thread should:
#- Identify all even factors of the given number.
#- Calculate and display the sum of even factors.
#OddFactor thread should:
#- Identify all odd factors of the given number.
#- Calculate and display the sum of odd factors.


import threading

def sumevnfactors(no):
    sum=0

    print("Even factors are:")
    for i in range(1,no+1):
        if no%i==0 and i%2==0:
            print(i,end=" ")
            sum=sum+i
    print("Sum of even factors is: ",sum)

def sumoddfactors(no):
    sum=0
    print("\nOdd factors are:")
    for i in range(1,no+1):
        if no%i==0 and i%2!=0:
            print(i,end=" ")
            sum=sum+i
    print("Sum of odd factors is: ",sum)

def main():
    no=int(input("Enter a number: "))
    t1=threading.Thread(target=sumevnfactors,args=(no,))
    t2=threading.Thread(target=sumoddfactors,args=(no,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()    

if __name__=="__main__":
    main()