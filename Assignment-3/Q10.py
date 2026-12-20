#Q10. Explain how python manage memory automatically.why dpes the prpgrammer not need explicitly allocate or free memory ?

#ans. Python uses a built-in garbage collector to manage memory automatically.
# The garbage collector keeps track of all the objects in memory and automatically frees up memory that is no longer being used. 
# This means that the programmer does not need to explicitly allocate or free memory,
#  as the garbage collector takes care of this automatically.

x=100

y=200

print(x)
print(y)

x=None
y=None
