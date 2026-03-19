HISTORIAL_PEDIDOS = "historial_pedidos.txt"

def pedir_cafe():
    print("\nSelecciona el tipo de café que deseas:")
    print("1. Espresso")
    print("2. Americano")
    print("3. Cappuccino")
    print("4. Latte")
    tipo_cafe = input("Ingrese el número correspondiente al tipo de café: ")
    
    cafes= {
        "1": "Espresso",
        "2": "Americano",
        "3": "Cappuccino",
        "4": "Latte"
    }
    if tipo_cafe in ["1", "2", "3", "4"]:
        print(f"Has pedido un {cafes[tipo_cafe]}. ¡Disfruta tu café!")
        # Aquí podrías agregar lógica para guardar el pedido en un historial
        with open(HISTORIAL_PEDIDOS, "a") as archivo:
            archivo.write(f"Pedido: {cafes[tipo_cafe]}\n")
    else:
        print("Opción no válida, por favor seleccione una opción del menú.")