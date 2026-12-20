#what is the difference between x=10 and x="ten" is this allowed why ?

#ans. In Python, x=10 assigns the integer value 10 to the variable x, while x="ten" assigns the string value "ten" to the variable x.
# # This is allowed because Python is a dynamically typed language, 
# which means that the type of a variable can change at runtime based on the value assigned to it.
#  Therefore, we can assign different types of values to the same variable without any issues.

x=10
print(type(x))

x="ten"
print(type(x))
