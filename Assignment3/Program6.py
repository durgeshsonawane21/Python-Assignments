import sys
Value = eval(input("The variable enter by the User is :"))

print("Data Type :",type(Value))
print("Memory Address :",id(Value))
print("Size in bytes :",sys.getsizeof(Value))