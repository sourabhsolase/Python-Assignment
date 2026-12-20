#Q1. What is the difference between a list and a tuple in Python?

# A list and tuple are used to store multiple values in python. the main difference between them is that a list is mutable, 
# meaning its elements can be changed after it is created, while a tuple is immutable, 
# meaning its elements cannot be changed once it is created.

# list-mutable, can be modified after creation, defined using square brackets [],uses more memory, slower than tuple, allows duplicate elements, can be nested
# tuple-immutable, cannot be modified after creation, defined using parentheses (), uses less memory, faster than list,
#  does not allow duplicate elements, can be nested

my_list = [11,21,51]
my_list[0] = 11
print(my_list)

my_tuple = (11,21,51)
print(my_tuple)
