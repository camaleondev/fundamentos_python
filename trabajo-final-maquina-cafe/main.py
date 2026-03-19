from menu import mostrar_menu
from pedidos import pedir_cafe
from historial_pedidos import ver_historial

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            pedir_cafe()
        elif opcion == "2":
            ver_historial()
        elif opcion == "3":
            print("Gracias por usar la máquina de café")
            break
        else:
            print("Opción no válida, por favor indique una de las opciones sugeridas")

if __name__ == "__main__":
    main()