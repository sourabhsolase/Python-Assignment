#Q5.Write a program which accept one number and check whether it is an palindrome or not

def CheckPalindrome(no):

    original = no
    reverse = 0

    while no > 0:
        digit = no % 10
        reverse = reverse * 10 + digit
        no = no // 10

    if original == reverse:
        print(original, "is a Palindrome Number")
    else:
        print(original, "is not a Palindrome Number")


def main():

    value = int(input("Enter the number: "))
    CheckPalindrome(value)


if __name__ == "__main__":
    main()