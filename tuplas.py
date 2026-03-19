# TUPLAS: las tuplas son un tipo de dato que permite almacenar una colección de elementos.
# Las tuplas son inmutables, es decir, no se pueden modificar después de su creación.
# Las tuplas se definen con paréntesis () y los elementos se separan por comas.
# Ejemplo de una tupla de números
numeros = (1, 2, 3, 4, 5)
# Ejemplo de una tupla de cadenas de texto
nombres = ("Juan", "María", "Pedro", "Ana")
# Ejemplo de una tupla mixta
mixta = (1, "Hola", 3.14, True)
# Acceder a los elementos de una tupla
print(numeros[0])  # Imprime el primer elemento de la tupla numeros
print(nombres[1])  # Imprime el segundo elemento de la tupla nombres
print(mixta[2])    # Imprime el tercer elemento de la tupla mixta
print(numeros[-1]) # Imprime el último elemento de la tupla numeros 
# Verificar si un elemento está en una tupla
print(2 in numeros)  # Imprime True si el número 2 está en la
print(5 in numeros)  # Imprime True si el número 5 está en la tupla numeros, de lo contrario imprime False
# Iterar sobre una tupla
for numero in numeros:
    print(numero)  # Imprime cada número en la tupla numeros    
# Obtener la longitud de una tupla
print(len(numeros))  # Imprime la cantidad de elementos en la tupla numeros
# Concatenar dos tuplas
tupla1 = (1, 2, 3)
tupla2 = (4, 5, 6)
tupla3 = tupla1 + tupla2  # Crea una nueva tupla con los elementos de ambas tuplas
print(tupla3)  # Imprime (1, 2, 3, 4, 5, 6)
# Repetir una tupla
tupla_repetida = tupla1 * 3  # Crea una nueva tupla con los elementos de tupla1 repetidos tres veces
print(tupla_repetida)  # Imprime (1, 2, 3, 1, 2, 3, 1, 2, 3)
# Obtener el índice de un elemento en una tupla
indice = numeros.index(4)  # Obtiene el índice del número 4 en la tupla numeros
print(indice)  # Imprime el índice del número 4 en la tupla numeros
# Contar la cantidad de veces que un elemento aparece en una tupla
print(numeros.count(4))  # Imprime la cantidad de veces que el número 4 aparece en la tupla numeros
# Desempaquetar una tupla
a, b, c, d, e = numeros  # Asigna cada elemento de la tupla numeros a una variable diferente
print(a)  # Imprime el valor de a, que es 1
print(b)  # Imprime el valor de b, que es 2
print(c)  # Imprime el valor de c, que es 3
print(d)  # Imprime el valor de d, que es 4
print(e)  # Imprime el valor de e, que es 5
 