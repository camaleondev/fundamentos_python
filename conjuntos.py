# conjuntos (set): Colecciones de elementos únicos, sin orden específico. 
# no permiten elementos duplicados.ni permiten indexación. 
# Se pueden usar para operaciones matemáticas como unión, intersección y diferencia.
# Crear un conjunto
conjunto_a = {1, 2, 3, 4}
conjunto_b = {3, 4, 5, 6}
# Operaciones con conjuntos
union = conjunto_a | conjunto_b  # Unión: {1, 2, 3, 4, 5, 6}
interseccion = conjunto_a & conjunto_b  # Intersección: {3, 4}
diferencia = conjunto_a - conjunto_b  # Diferencia: {1, 2}
# Imprimir resultados   print("Conjunto A:", conjunto_a)
print("Conjunto B:", conjunto_b)
print("Unión:", union)
print("Intersección:", interseccion)
print("Diferencia:", diferencia)    

for elemento in conjunto_a:
    print("Elemento en conjunto A:", elemento)  
# Agregar un elemento a un conjunto
conjunto_a.add(5)  # conjunto_a ahora es {1, 2, 3, 4, 5}
# Eliminar un elemento de un conjunto   
conjunto_a.remove(2)  # conjunto_a ahora es {1, 3, 4, 5}
# Verificar si un elemento está en un conjunto
if 3 in conjunto_a:
    print("El número 3 está en el conjunto A")  
# update: Agregar múltiples elementos a un conjunto
conjunto_a.update({6, 7})  # conjunto_a ahora es {1, 3, 4, 5, 6, 7}
# clear: Eliminar todos los elementos de un conjunto
conjunto_b.clear()  # conjunto_b ahora es un conjunto vacío set()
# copy: Crear una copia de un conjunto
conjunto_c = conjunto_a.copy()  # conjunto_c es una copia de conjunto_a
# pop: Eliminar y devolver un elemento aleatorio de un conjunto
elemento_eliminado = conjunto_a.pop()  # Elimina un elemento aleatorio de conjunto_a
print("Elemento eliminado de conjunto A:", elemento_eliminado)  
# discard: Eliminar un elemento de un conjunto sin generar error si no existe
conjunto_a.discard(10)  # No genera error, ya que el elemento 10 no está en conjunto_a
# isdisjoint: Verificar si dos conjuntos no tienen elementos en común
if conjunto_a.isdisjoint(conjunto_b):
    print("Los conjuntos A y B no tienen elementos en común")  
# intersection_update: Actualizar un conjunto con la intersección de sí mismo y otro conjunto
conjunto_a.intersection(conjunto_b)  # conjunto_a ahora es {3, 4} (intersección con conjunto_b)
