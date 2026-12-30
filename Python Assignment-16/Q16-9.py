
#Q9.Write a program which displays the first 10 even numbers on the screen.

def Display():

    for i in range(2,21):
        if(i%2==0):
            print(i,end=" ")

def main():

    Display()
if __name__=="__main__":
    main()