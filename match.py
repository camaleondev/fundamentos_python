dia = int(input("Ingrese un número del 1 al 7 para representar el día de la semana: "))
match dia:
    case 1:
        print("Es lunes.")
    case 2:
        print("Es martes.")
    case 3:
        print("Es miércoles.")
    case 4:
        print("Es jueves.")
    case 5:
        print("Es viernes.")
    case 6:
        print("Es sábado.")
    case 7:
        print("Es domingo.")
    case _:
        print("Número de día no válido.")