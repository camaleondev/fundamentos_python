#indice
texto = "Este es un Texto"
print(texto[0])  # Imprime el primer carácter
print(texto[-1])  # Imprime el último carácter

print(texto[0:])  # Imprime desde el primer carácter hasta el final
print(texto[:])   # Imprime toda la cadena  

curso = "este curso es de JavaScript"
print(curso.replace("JavaScript", "Python"))  # Reemplaza "JavaScript" por "Python"     

textoDividido =texto.split(" ")
print(textoDividido)  # Imprime una lista de palabras separadas por espacios

#Normalizacion de texto
texto2 = "   Este es un texto con espacios al INICIO y al final  "
print("inicio".lower() in texto2.lower())