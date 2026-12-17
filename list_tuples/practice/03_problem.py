# Check that a tuple type cannot be changed in python
tup=(1,2)
print(type(tup))
tup=list(tup)
n=list(tup)
print(n)