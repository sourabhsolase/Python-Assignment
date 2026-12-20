#Q3.Predict the output and explain the reason.

# Ans.NameError: name 'x' is not defined
#the varibale x is defined inside the function fun() and it is a local variable. It cannot be accessed outside the function. When we try to print x outside the function, it raises a NameError because x is not defined in that scope.

def fun():
 x=10
 print(x)

fun()
print(x)
