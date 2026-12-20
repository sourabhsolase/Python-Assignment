#Q4, write afunction that does not return anything but print a message,explainn the default return value.
#ans. A funcion that does not explictly return a value will return None by default. In this case, 
# the function display() does not have a return statement, so when we call it and try to print its return value,
#  it will print None.


def display():
    print("this is a function that does not return anything")
    result=display()
    print("the default return value of a function that does not return anything is:",result)