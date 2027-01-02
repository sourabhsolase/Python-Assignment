#Q3.Find Even and Odd Elements in a List Using Threads
#Design a Python application that creates two threads named EvenList and OddList.

#Both threads should accept a list of integers as input.

#EvenList thread should:
#- Extract all even elements from the list.
#- Calculate and display their sum.
#OddList thread should:
#- Extract all odd elements from the list.
#- Calculate and display their sum.
#Threads should run concurrently.

import threading

def sumeven(no):
    sum=0
    print("the even elements are:")
    for i in no:
        if i%2==0:
            print(i,end=" ")
            sum=sum+i
            print("\n")
    print("sum of even elements :",sum)

def sumodd(no):
    sum=0
    print("the odd elements are:")
    for i in no:
        if i%2 !=0:
            print(i,end=" ")
            sum=sum+i
            print("\n")
    print("sum of Odd elements :",sum)  
def main():
    no= int(input("Enter the number of elements in the list: "))
    numbers=[]
    for i in range(no):
     num=int(input("Enter the elemets:"))
     numbers.append(num)

    t1=threading.Thread(target=sumeven,args=(numbers,))
    t2=threading.Thread(target=sumodd,args=(numbers,))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

if __name__=="__main__":
    main()    