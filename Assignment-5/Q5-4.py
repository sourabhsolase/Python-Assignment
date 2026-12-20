#Q4. Predict the ouput

ba=bytearray([65,66,67])
ba[0]=97

print(ba)   


#output is bytearray(b'aBC')
# we create a bytearray containing three values 65,66,67.
# this operation is allowed brcause bytearray is mutable.e can modify its elements after creation.
