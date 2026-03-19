# operadores de asignacion
x = 5
x = x + 3 # x ahora es igual a 8
print(x)
x += 3 # x ahora es igual a 11
print(x)
x -= 2 # x ahora es igual a 9
print(x)
x *= 2 # x ahora es igual a 18  
print(x)
x /= 3 # x ahora es igual a 6.0
print(x)
x //= 2 # x ahora es igual a 3.0
print(x)
x %= 2 # x ahora es igual a 1.0
print(x)
x **= 3 # x ahora es igual a 1.0
print(x)    

#WALRUS
# El operador walrus (:=) permite asignar un valor a una variable como parte de
# una expresión, lo que puede ser útil para evitar repetir llamadas a funciones.
# Ejemplo sin el operador walrus
n = len("Hola mundo")
if n > 5:
    print("La longitud de la cadena es mayor que 5:", n)

# Ejemplo con el operador walrus
if (n := len("Hola mundo")) > 5:
    print("La longitud de la cadena es mayor que 5:", n)    