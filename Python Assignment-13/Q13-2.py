#Q2.Write a program which accepts radius of circle and print area of circle.

def Area(radiusX):
    
    area=3.14*radiusX*radiusX

    return area


def main():
    
    radius=float(input("Enter the radius of circle :"))

    ans = Area(radius)

    print("Area of circle is :",ans) 
if __name__=="__main__":
    main()   
