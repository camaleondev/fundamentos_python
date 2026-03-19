ARCHIVO_PEDIDOS = "historial_pedidos.txt"

def ver_historial():
    try:
        print("\nHistorial de Pedidos:")    
        with open(ARCHIVO_PEDIDOS, "r") as archivo:
            pedidos = archivo.readlines()
            if pedidos:
                for i, pedido in enumerate(pedidos, start=1):
                    print(f"{i}. {pedido.strip()}")
            else:
                print("\nNo hay pedidos en el historial.")
    except FileNotFoundError:
        print("\nNo se ha encontrado el historial de pedidos. Aún no se han realizado pedidos.")
