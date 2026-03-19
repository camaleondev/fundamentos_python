#lambda es una función anónima, es decir, una función sin nombre. 
# Se utiliza para crear funciones pequeñas y simples de manera rápida. 
# La sintaxis básica de una función lambda es la siguiente: 
# lambda argumentos: expresión
# Ejemplo de función lambda para sumar dos números
suma = lambda x, y: x + y
resultado = suma(5, 3)  # Llama a la función lambda con los argumentos 5 y 3, y almacena el resultado en la variable resultado
print("El resultado de la suma es:", resultado)  # Imprime el resultado de la suma
# Ejemplo de función lambda para verificar si un número es par
es_par = lambda numero: numero % 2 == 0