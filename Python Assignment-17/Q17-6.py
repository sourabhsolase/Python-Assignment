#Q6.Write a program which accepts one number from the user and displays the below pattern.

def Display(no):

    for i in range(1,no):
        for j in range(no-i):
            print("*", end=" ")

        print()


def main():

    value = int(input("Enter the number: "))

    Display(value)


if __name__ == "__main__":
    main()