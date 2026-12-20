# Q3.predict the output 

lst=[10,20,30]
tpl=(10,20,30)

lst[0]=100
tpl[0]=100

# tpl[0]=100
#TypeError: 'tuple' object does not support item assignment
#the first statement lst[0]=100 works because lists are mutable, allowing modification of their elements.
#the second statement tpl[0]=100 raises a TypeError because tuples are immutable, meaning their elements cannot be changed 
# after creation.