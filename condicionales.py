# Condicionales
# if, elif, else
edad = int(input("Ingrese su edad: "))
if edad >= 18:
    print("Eres mayor de edad.")
elif edad >= 13:
    print("Eres un adolescente.")
else:
    print("Eres un niño.")

if edad >= 18:
    pass # No se hace nada, pero se necesita para evitar un error de sintaxis