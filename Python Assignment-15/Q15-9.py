
#Q9.Write a lambda function using reduce()which accepts a list of numbers and return the product of elements 
from functools import reduce

Product = lambda no1, no2: no1 * no2

def main():

    size = int(input("Enter number of elements: "))

    data = []

    for i in range(size):
        value = int(input("Enter number: "))
        data.append(value)

    result = reduce(Product, data)

    print("Original List:", data)
    print("Product of all elements:", result)


if __name__ == "__main__":
    main()