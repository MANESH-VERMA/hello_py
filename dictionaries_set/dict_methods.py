marks={
    'manesh':98,
    'subham':95,
    'rancho':80
}
print(marks,type(marks))

print(marks.items())
print(marks.keys())
print(marks.get("subham"))
marks.update({"subham":50,"renuka":20})
print(marks)
print(marks.get("manesh"))  # prints 98
print(marks["manesh"])  #prints 98

print(marks.get("manesh1"))  #prints None
print(marks["manesh1"])  #give Keyerror