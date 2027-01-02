#Q5.Execute Threads Sequentially Using Synchronization
#Design a Python application that creates two threads named Thread1 and Thread2.
#- Thread1 should display numbers from 1 to 50.
#- Thread2 should display numbers from 50 to 1 in reverse order.
#Ensure that:
#- Thread2 starts execution only after Thread1 has completed.
#- Use appropriate thread synchronization.



import threading

def display_1to50():
    for i in range(1,51):
        print(i,end=" ")
    print("\n")

def display_50to1():
    for i in range(50,0,-1):
        print(i,end=" ")
    print("\n")

def main():
    
    t1=threading.Thread(target=display_1to50)
    t2=threading.Thread(target=display_50to1)

    t1.start()
    t1.join() 
    

    t2.start()
    t2.join()

if __name__=="__main__":
    main()            