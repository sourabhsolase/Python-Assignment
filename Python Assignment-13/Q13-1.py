
#Q1.Write a program which accepts length and width  of the rectangle and print area.   

def Area(lengthX,widthX):

    area=lengthX*widthX

    return area

def main():

    length=int(input("Enter the length for the rectangle :"))
    width=int(input("Enter the width for the rectangle :"))

    ans=Area(length,width)

    print("Area of rectangle is :", ans)

if __name__=="__main__":
    main()
