#Q6.Write a program to display data type,memory address and size in byte of a varibale
#ans. In Python, we can use the built-in functions type(), id() and sys.getsizeof() to display the data type, 
# memory address and size in bytes of a variable respectively.

import sys

x = 5
print("Data Type:", type(x))
print("Memory Address:", id(x))
print("size of varibale x in bytes:",sys.getsizeof(x))
