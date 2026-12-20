# Q2. Why are tuples faster than lists ?
# Tuples are faster than lists because they are immutable, which means their size and type cannot be changed after creation.
#  This allows Python to optimize memory allocation and access patterns for tuples, making them more efficient 
# in terms of both time and space complexity compared to lists, which are mutable and require additional overhead for modification
#  operations.

#tuple- strong fixed information such as days of week or GPS coordinates, 
# list-weak information such as names of students in a class or items in a shopping cart

student=("Sourabh",25,"pune")
print("student details :", student)

print("student name :", student[0])
print("student age :", student[1])
print("student city :", student[2])