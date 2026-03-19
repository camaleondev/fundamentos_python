try:   
    numero = 10 / 0 
except ZeroDivisionError:
    print("No se puede dividir por cero.")

try:
    numero = int("abc")
except ValueError:
    print("No se puede convertir a entero.")
finally:    
    print("Este bloque se ejecuta siempre.") 