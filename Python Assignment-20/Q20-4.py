#Q4.Count Lowercase, Uppercase and Digits Using Threads
#Design a Python application that creates three threads named Small, Capital, and Digits.

#All threads should accept a string as input.

#Small thread should:

#- Count and display the number of lowercase characters.

#Capital thread should:

#- Count and display the number of uppercase characters.

#Digits thread should:

#- Count and display the number of numeric digits.

#Each thread must also display:
#- Thread ID
#- Thread Name

import threading

def Small(value):
    count = 0

    for i in value:
        if i >= 'a' and i <= 'z':
            count = count + 1

    print("Lowercase characters:", count)
    print("Thread ID:", threading.get_ident())
    print("Thread Name:", threading.current_thread().name)


def Capital(value):
    count = 0

    for i in value:
        if i >= 'A' and i <= 'Z':
            count = count + 1

    print("Uppercase characters:", count)
    print("Thread ID:", threading.get_ident())
    print("Thread Name:", threading.current_thread().name)


def Digits(value):
    count = 0

    for i in value:
        if i >= '0' and i <= '9':
            count = count + 1

    print("Numeric digits:", count)
    print("Thread ID:", threading.get_ident())
    print("Thread Name:", threading.current_thread().name)


def main():
    value = input("Enter a string: ")

    t1 = threading.Thread(target=Small, args=(value,), name="Small")
    t2 = threading.Thread(target=Capital, args=(value,), name="Capital")
    t3 = threading.Thread(target=Digits, args=(value,), name="Digits")

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()


if __name__ == "__main__":
    main()