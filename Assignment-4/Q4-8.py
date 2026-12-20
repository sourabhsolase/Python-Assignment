#Q8. What is the range data type in python ? How is it different from a list Numbers?

# The range data type in python is used to generate a sequence of numbers. It is commonly used in for loops to iterate a specific
#  number of times.
# The main difference between a range and a list is that a range is an immutable sequence of numbers, 
# while a list is a mutable collection of elements. A range does not store all the values in memory at once, 
# but generates them on-demand, making it more memory-efficient for large sequences.

r=range(5)

print(list(r))
