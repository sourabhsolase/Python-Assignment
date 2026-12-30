#Q10.Accept a name from the user and display the length of the name.

def Display(name):
    count=0
    for i in name:
        count=count+1

    return count
    
def main():

    name=input("Enter the name :")

    ret=Display(name)

    print("Length of ",name,"is",ret)

if __name__=="__main__":
    main()       