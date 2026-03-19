#funcion: es una porcion de codigo que se puede reutilizar, es decir,   
# se puede llamar varias veces a lo largo del programa, y cada vez que se llama, 
# se ejecuta el codigo que esta dentro de la funcion.
# Las funciones pueden recibir argumentos (valores de entrada) y pueden devolver 
# un valor de salida utilizando la palabra clave return.

def saludar(nombre):
    print(f"Hola, {nombre}! Esta es mi función.")
saludar("Juan")  # Llama a la función con el argumento "Juan"
def sumar(a, b):
    return a + b
resultado = sumar(5, 3)  # Llama a la función sumar con los argumentos 5 y 3, y almacena el resultado en la variable resultado
print("El resultado de la suma es:", resultado)  # Imprime el resultado de la suma
def es_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False    
numero = 4
if es_par(numero):
    print(f"El número {numero} es par.")
else:    
    print(f"El número {numero} es impar.")

        