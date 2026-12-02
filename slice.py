a = "Yogesh"
b = a [1:6]
print(b)

# or 

a = "Yogesh"
b = slice(1,6)
print(a[b])

# upper case 
a = "yogesh"
print(a.upper())

# lower case 
a = "YOGESH"
print(a.lower())

# Remove whitespace
a = "   Hello, World     "
print(a)
print(a.strip())

# replace string 
a = "yogesh"
print(a.replace("y", "Y"))

# split string 
a = "Hello, World"
print(a.split(","))