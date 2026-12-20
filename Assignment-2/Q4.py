#Q.4 What is the purpose of getsizeof()?why is memory size different data types ?

#The Getsize()function is used to calculate teh memory size occupied by an object in bytes
#it is available in the sys module
import sys
a=10
b=10.5
c="ganesh"
d=[10,20,30]
print(sys.getsizeof(a))
print(sys.getsizeof(b))
print(sys.getsizeof(c))
print(sys.getsizeof(d))

# memory size is differnt because differnt data types have different internal structure
#  and storage requirments.
