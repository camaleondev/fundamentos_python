from turtle import pos


x = 1
y = 2.5
z = 4j

print(type(x))  # <class 'int'>
print(type(y))  # <class 'float'>
print(type(z))  # <class 'complex'>

positivo = 10
negativo = -5   

imaginario = 3j

xf = float(x)  # Convertir entero a flotante
print(xf)  # 1.0
print(type(xf))  # <class 'float'>

ye = int(y)  # Convertir flotante a entero (trunca la parte decimal)
print(ye)  # 2
print(type(ye))  # <class 'int'>
entero = 5 
flotante = 2.5

enteroComplejo = complex(entero)  # Convertir entero a complejo
flotanteComplejo = complex(flotante)  # Convertir flotante a complejo

print(enteroComplejo)  # (5+0j)
print(flotanteComplejo)  # (2.5+0j) 
print(type(enteroComplejo))  # <class 'complex'>
print(type(flotanteComplejo))  # <class 'complex'>

import random
print(random.randrange(1, 10))  # Imprime un número aleatorio entre 1 y 10 (excluyendo 10)

