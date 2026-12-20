# Q5. Predict the output.

s="Python"
print(id(s))

s=s+"3"
print(id(s))


#2660990171152
#2660990417632

# s refers to the string "python", id(s) display the memory address of the string object "Python". 
# When we concatenate "3" to it, a new string object "Python3" is created in memory, and s now refers to this new object.
#  The id(s) after concatenation will display the memory address of the new string object "Python3",
#  which is different from the original string's memory address.
# string are immutable in python .python creates anew string insted of modifying the existing string.
