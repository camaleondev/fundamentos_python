v = True
f = False

print(v and f)
print(v or f)

print(5 > 3)  # True    
print(5 < 3)  # False
print(5 == 5)  # True
print(5 != 3)  # True   
print(not v)  # False
print(not f)  # True

print(type(v))  # <class 'bool'>
print(type(f))  # <class 'bool'> 

print(bool("Hola Mundo"))  # True
print(bool(""))  # False 

print(bool("abc"))  # True
print(bool("123"))  # True
print(bool(["pera", "manzana"]))  # True

print(bool(""))  # False
print(bool("0"))  # False
print(bool([]))  # False
print(bool(None))  # False  

x = 123
print(isinstance(x, int))  # True
print(isinstance(x, str))  # False  