# operadores aritmeticos
from re import X


X = 10   
y = 5
suma = X + y
resta = X - y
multiplicacion = X * y
division = X / y # resultado es un numero decimal
division_entera = X // y # resultado es un numero entero    
modulo = X % y # resultado es el residuo de la division
exponente = X ** y # resultado es X elevado a la potencia de y  
print("Suma:", suma)
print("Resta:", resta)  
print("Multiplicacion:", multiplicacion)
print("Division:", division)
print("Division entera:", division_entera)
print("Modulo:", modulo)
print("Exponente:", exponente)

par = 4
modulo_par = par % 2
if modulo_par == 0:
    print(par, "es un numero par")
impar = 7
modulo_impar = impar % 2
if modulo_impar != 0:
    print(impar, "es un numero impar")

# parentesis
# Exponentes
# multiplicacion, division, division entera, modulo
# suma, resta  
# comparacion de identidad y pertencia
# logicos
