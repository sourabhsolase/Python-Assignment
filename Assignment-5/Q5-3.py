#Q3.What isthe difference between bytes and bytearry?mention mutability an use cases.
 
#both bytes and bytearray are used to store binary data in python.

#the main difference is mutability
#Bytes -immutable, cannot modify values, used for fixed binary data, created using bytes()

#bytearray- mutable, can modify values used for changeable binary data,created using bytearray()

b=bytes([65,66,67])
ba=bytearray([65,66,67])

print(b)
print(ba)

