#Q4. Using filter(), map() and reduce() – Sum of Squares of Even Numbers
#Write a Python program that contains filter(), map() and reduce() functions.
#- Create one list of numbers accepted from the user.
#- Use the filter() function to filter out all even numbers.
#- Use the map() function to calculate the square of each filtered number.
#- Use the reduce() function to calculate the addition of all the squared numbers.

from functools import reduce

fnumber=lambda no:no%2==0

mnumber=lambda no:no**2

rnumber=lambda no1,no2:no1+no2

def main():
    no =int(input("Enter the number of elements in the list: "))
    numbers=[]
    for i in range(no):
        num=int(input("Enter the elemets:"))
        numbers.append(num)

    print("Original list:", numbers)

    fnumbers=list(filter(fnumber,numbers))
    print("Filtered list:", fnumbers)
    
    mnumbers=list(map(mnumber,fnumbers))
    print("Mapped list:", mnumbers)
    
    sum=reduce(rnumber,mnumbers)
    print("Sum of squares of even numbers:", sum)

if __name__=="__main__":
    main()

