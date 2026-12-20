
# Q7. Predict the output.

d={1:"one",1: "one", 2:"two"}

print(d)

#{1: 'one', 2: 'two'}

#Python dictionaries do not allow duplicate keys. In this case, the key '1' is repeated, 
# and the last value associated with that key ("one") will overwrite any previous values. Therefore,
#  the final dictionary will only contain unique keys, resulting in {1: 'one', 2: 'two'}.
