def fun():
    X = 10
    print(X)

fun()
print(X) # NameError: name 'X' is not defined ,because print(X) outside the function give nameerror because X is a local variable 
          # it is only accessed inside the function. 