# Q.2 What is the difference between the following.


#Interger varibles, both refer to the same caches interger object in CPython
#same ID in this example , a is b returns True.

a=10
b=10
print(id(a))
print(id(b))
print(a is b)

print("Interger varibles, both refer to the same caches interger object in CPython, same ID in this example , a is b returns True.")

#List varibles both create separate list objets differnt ID ,a is b returns false.

a=[10]
b=[10]
print(id(a))
print(id(b))
print(a is b)
print("List varibles both create separate list objets differnt ID ,a is b returns false.")
