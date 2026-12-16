string1='hello world'
string2="hello world"
string3='''hello world'''
string4="""hello world"""

print(string1)
print(string2)
print(string3)
print(string4)

#string slicing 
print(string1[0:5])
print(string1[-11:-6])
print(string1[6:11])
#some funtions on string

print(len(string1))
print(string1.endswith("nd"))
print(string1.count(" "))
print(string1.capitalize())
print(string1.find("w"))
print(string1.replace("hello","namastey"))

#slicing with skip values
word="amazing"
print(len(word))
print(word[0:len(word):2])


#some other slicing techniques
print(word[:7]) #same as print(word[0:7])
print(word[0:]) #same as print(word[0:len(var)])