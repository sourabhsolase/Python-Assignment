#Q3.Write a Python program that contains filter(), map() and reduce() functions.
#- Create one list of numbers accepted from the user.
#- Use the filter() function to filter out all numbers greater than or equal to 70 and less than or equal to 90.
#- Use the map() function to increase each filtered number by 10.
#- Use the reduce() function to calculate the product of all the numbers.

from functools import reduce

fnumbers=lambda x: x>=70 and x<=90
mnumbers=lambda x:x+10
rnumbers=lambda x,y:x*y 
def main():
    no=int(input("Enter the number of elements in the list: "))
    numbers=[]
    for i in range(no):
        num=int(input("Enter number: "))
        numbers.append(num)

    print("Original list:", numbers)
    
    filtered_numbers = list(filter(fnumbers, numbers))
    print("Filtered list:", filtered_numbers)
    
    mapped_numbers = list(map(mnumbers, filtered_numbers))
    print("Mapped list:", mapped_numbers)

    product = reduce(rnumbers, mapped_numbers)
    print("Product of all numbers:", product)

if __name__=="__main__":
    main()
