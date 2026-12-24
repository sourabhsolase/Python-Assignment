#Q4. Write a program which accept one number and print binary equivalent    

def Binary(no):

    binary = ""

    while (no > 0):

        digit = no % 2
        binary = str(digit) + binary
        no = no // 2

    print("Binary equivalent is:", binary)


def main():

    value = int(input("Enter the number: "))

    Binary(value)


if __name__ == "__main__":
    main()
