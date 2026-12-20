#Q1.What is bytes in python?Why aret they immutable?

#In Python, `bytes` is a built-in data type that represents a sequence of immutable bytes. 
# It is used to handle binary data, such as files, network protocols, and   
# other low-level data structures. Each element in a `bytes` object is an integer 
# in the range of 0 to 255, which corresponds to a single byte.

#Bytes are immutable in Python because they are designed to be a fixed-size sequence of bytes
# . Once a `bytes` object is created, its contents cannot be changed.   
#  This immutability provides several benefits:


b=bytes([65, 66, 67]) 
print(b)  
