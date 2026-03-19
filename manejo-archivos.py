#open(nombre, modo)
#r: lectura
#w: escritura (sobrescribe el archivo)  
#a: agregar contenido al final del archivo
#x: crear un nuevo archivo (genera un error si el archivo ya existe)
#r+: lectura y escritura (no sobrescribe el archivo, pero permite escribir en cualquier parte del archivo)
# Abrir un archivo para lectura 
# archivo = open("archivo.txt", "r")
# # Leer el contenido del archivo
# contenido = archivo.read()
# print(contenido)
# # Cerrar el archivo
# archivo.close()
# # Abrir un archivo para escritura (crea el archivo si no existe)
# archivo = open("archivo.txt", "w")
# # Escribir contenido en el archivo
# archivo.write("Hola, este es un archivo de ejemplo.\n")
# archivo.write("Esta es la segunda línea.\n")
# # Cerrar el archivo
# archivo.close()
# # Abrir un archivo para agregar contenido (no borra el contenido existente)
# archivo = open("archivo.txt", "a")
# # Agregar más contenido al archivo
# archivo.write("Esta es una línea adicional.\n")
# # Cerrar el archivo
# archivo.close()
# # Abrir un archivo para lectura y escritura
# archivo = open("archivo.txt", "r+")
# # Leer el contenido del archivo
# contenido = archivo.read()
# print(contenido)
# # Escribir contenido al final del archivo
# archivo.write("Esta es otra línea al final del archivo.\n")
# # Cerrar el archivo
# archivo.close()
# Usar with para manejar archivos (automáticamente cierra el archivo)

try:
    with open("archivo.txt", "r") as archivo:
        contenido = archivo.read()
    print(contenido)   
except FileNotFoundError:
    open ("archivo.txt", "")
    print("El archivo no existe.")

try:
    with open("archivo.txt", "a") as archivo:
        archivo.write("Hola, este es un archivo de ejemplo.\n")
        archivo.write("Esta es la segunda línea.\n")
    with open("archivo.txt", "r") as archivo:
        print(archivo.read())
except FileNotFoundError:
    print("El archivo no existe.")
