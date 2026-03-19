# Coleccion de pares clave-valor, donde cada clave es única y se asocia a un valor específico.
# Se pueden usar para almacenar y acceder a datos de manera eficiente mediante claves.
# Crear un diccionario
diccionario = {"nombre": "Juan", "edad": 30, "ciudad": "Madrid"}
# Acceder a un valor mediante su clave
nombre = diccionario["nombre"]  # "Juan"        
# Agregar o actualizar un par clave-valor
diccionario["profesion"] = "Ingeniero"  # Agrega una nueva clave "profesion" con el valor "Ingeniero"
diccionario["edad"] = 31  # Actualiza el valor de la clave "edad" a 31
# Eliminar un par clave-valor   
del diccionario["ciudad"]  # Elimina la clave "ciudad" y su valor asociado
# Verificar si una clave está en el diccionario
if "nombre" in diccionario:
    print("La clave 'nombre' está en el diccionario")
# uppdate: Agregar múltiples pares clave-valor a un diccionario
diccionario.update({"pais": "España", "idioma": "Español"}) 
# pop: Eliminar y devolver el valor asociado a una clave específica
valor_eliminado = diccionario.pop("profesion")  # Elimina la clave "profesion" y devuelve su valor "Ingeniero"
print("Valor eliminado de diccionario:", valor_eliminado)   
# clear: Eliminar todos los pares clave-valor de un diccionario
diccionario.clear()  # diccionario ahora es un diccionario vacío {}     
# popitem: Eliminar y devolver un par clave-valor aleatorio de un diccionario
diccionario["nombre"] = "Ana"
diccionario["edad"] = 25
for k in diccionario:
    print("Clave:", k, "Valor:", diccionario[k])
print("---------------")
for v in diccionario.values():
    print("Valor:", v)  
print("---------------")
for k, v in diccionario.items():
    print("Clave:", k, "Valor:", v) 

#Diccionarios anidados: Un diccionario puede contener otros diccionarios como valores, lo que permite crear estructuras de datos más complejas.
diccionario_anidado = {
    "persona1": {"nombre": "Ana", "edad": 25},
    "persona2": {"nombre": "Juan", "edad": 30}
}