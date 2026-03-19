# LISTAS: las listas son un tipo de dato que permite almacenar una colección de elementos.
# Las listas se pueden modificar, es decir, se pueden agregar, eliminar o cambiar elementos.
# Las listas se definen con corchetes [] y los elementos se separan por comas.
# Ejemplo de una lista de números
numeros = [1, 2, 3, 4, 5]
# Ejemplo de una lista de cadenas de texto
nombres = ["Juan", "María", "Pedro", "Ana"]
# Ejemplo de una lista mixta
mixta = [1, "Hola", 3.14, True]
# Acceder a los elementos de una lista
print(numeros[0])  # Imprime el primer elemento de la lista numeros
print(nombres[1])  # Imprime el segundo elemento de la lista nombres
print(mixta[2])    # Imprime el tercer elemento de la lista mixta
print(numeros[-1]) # Imprime el último elemento de la lista numeros 
# Modificar un elemento de una lista
numeros[0] = 10  # Cambia el primer elemento de la lista numeros a 10
print(numeros)    # Imprime la lista numeros modificada 
# Agregar un elemento a una lista
numeros.append(6)  # Agrega el número 6 al final de la lista numeros
print(numeros)     # Imprime la lista numeros con el nuevo elemento 
# Eliminar un elemento de una lista
numeros.remove(3)  # Elimina el número 3 de la lista numeros
print(numeros)     # Imprime la lista numeros sin el número 3   
# Obtener la longitud de una lista
print(len(numeros))  # Imprime la cantidad de elementos en la lista numeros
# Concatenar dos listas
lista1 = [1, 2, 3]
lista2 = [4, 5, 6]
lista_concatenada = lista1 + lista2  # Combina las dos listas en una nueva lista
print(lista_concatenada)  # Imprime la lista concatenada
# Repetir una lista
lista_repetida = lista1 * 3  # Repite la lista1 tres veces
print(lista_repetida)  # Imprime la lista repetida
# Verificar si un elemento está en una lista
print(2 in lista1)  # Imprime True si el número 2 está en la lista1, de lo contrario imprime False
print(5 in lista1)  # Imprime True si el número 5 está en la lista1, de lo contrario imprime False  
# Iterar sobre una lista
for numero in numeros:
    print(numero)  # Imprime cada número en la lista numeros
# Ordenar una lista
numeros.sort()  # Ordena la lista numeros en orden ascendente
print(numeros)   # Imprime la lista numeros ordenada
# Invertir una lista
numeros.reverse()  # Invierte el orden de los elementos en la lista numeros
print(numeros)    # Imprime la lista numeros invertida
# Obtener el índice de un elemento en una lista
indice = numeros.index(4)  # Obtiene el índice del número 4 en la lista numeros
print(indice)  # Imprime el índice del número 4 en la lista numeros
# Contar la cantidad de veces que un elemento aparece en una lista
print(numeros.count(4))  # Imprime la cantidad de veces que el número 4 aparece en la lista numeros 
# Limpiar una lista
numeros.clear()  # Elimina todos los elementos de la lista numeros
print(numeros)  # Imprime la lista numeros vacía
