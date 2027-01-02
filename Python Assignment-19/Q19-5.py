#Q5.Using filter(), map() and reduce() – Maximum of Doubled Prime Numbers
#Write a Python program that contains filter(), map() and reduce() functions.
#- Create one list of numbers accepted from the user.
#- Use the filter() function to filter out all prime numbers.
#- Use the map() function to multiply each prime number by 2.
#- Use the reduce() function to return the maximum number from the resulting list.
#- You can also use normal functions instead of lambda functions.

from functools import reduce
def checkprime(num):
    if num<=1:
        return False
    for i in range(2,num):
        if num%i==0:
            return False

    return True
fnumber=lambda no:checkprime(no)
mnumber=lambda no:no*2
rnumber=lambda no1,no2:no1 if no1>no2 else no2


def main():
    value=int(input("Enter the number of elements in the list: "))
    numbers=[]
    for i in range(value):
        num=int(input("Enter the elements:"))
        numbers.append(num) 
    
    filtered_numbers=list(filter(fnumber, numbers))
    print("Filtered list of prime numbers:", filtered_numbers)

    doubled_numbers=list(map(mnumber, filtered_numbers))
    print("Doubled prime numbers:", doubled_numbers)

    max_number=reduce(rnumber, doubled_numbers)
    print("Maximum of doubled prime numbers:", max_number)

if __name__=="__main__":
    main()
       