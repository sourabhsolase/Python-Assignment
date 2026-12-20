#Q4. Exlain why strings are immutable in python.

#Strings are immutable in python ,which means we cannot change their original charactrs after creating them.
#When we tey to modify a string,python creates a new string insted of changing the original string.


a="Jay" 

a=a+" Ganesh"
print(a)

# The variable 'a' initially holds the string "Jay". When we concatenate " Ganesh" to it,
#  Python creates a new string "Jay Ganesh" and assigns it back to 'a'. 
# The original string "Jay" remains unchanged in memory, demonstrating the immutability of strings in Python.