from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def solicitar_precio() -> float:
    while True:
        texto_precio = input("Precio: ")
        try:
            precio = float(texto_precio)
            if precio <= 0:
                print("El precio debe ser mayor a cero. Intente nuevamente.")
                continue
            return precio
        except ValueError:
            print("Debe ingresar un valor numérico válido para el precio.")


def registrar_producto(restaurante: Restaurante) -> None:
    print("\n--- Registrar producto ---")
    codigo: str = input("Código: ")
    nombre: str = input("Nombre: ")
    categoria: str = input("Categoría: ")
    precio: float = solicitar_precio()

    producto = Producto(codigo, nombre, categoria, precio)
    registrado: bool = restaurante.registrar_producto(producto)

    if registrado:
        print(f"Producto '{nombre}' registrado correctamente.")
    else:
        print(f"Ya existe un producto con el código '{codigo}'.")


def registrar_bebida(restaurante: Restaurante) -> None:
    print("\n--- Registrar bebida ---")
    codigo: str = input("Código: ")
    nombre: str = input("Nombre: ")
    categoria: str = input("Categoría: ")
    precio: float = solicitar_precio()
    tamano: str = input("Tamaño (pequeño/mediano/grande): ")
    tipo_envase: str = input("Tipo de envase (vidrio/plástico/lata): ")

    bebida = Bebida(codigo, nombre, categoria, precio, tamano, tipo_envase)
    registrado: bool = restaurante.registrar_producto(bebida)

    if registrado:
        print(f"Bebida '{nombre}' registrada correctamente.")
    else:
        print(f"Ya existe un producto con el código '{codigo}'.")


def registrar_cliente(restaurante: Restaurante) -> None:
    print("\n--- Registrar cliente ---")
    identificacion: str = input("Identificación: ")
    nombre: str = input("Nombre: ")
    correo: str = input("Correo: ")

    cliente = Cliente(identificacion, nombre, correo)
    registrado: bool = restaurante.registrar_cliente(cliente)

    if registrado:
        print(f"Cliente '{nombre}' registrado correctamente.")
    else:
        print(f"Ya existe un cliente con la identificación '{identificacion}'.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- Productos registrados ---")
    productos = restaurante.listar_productos()

    if not productos:
        print("No hay productos registrados todavía.")
        return

    for informacion in productos:
        print(informacion)


def listar_clientes(restaurante: Restaurante) -> None:
    print("\n--- Clientes registrados ---")
    clientes = restaurante.listar_clientes()

    if not clientes:
        print("No hay clientes registrados todavía.")
        return

    for informacion in clientes:
        print(informacion)


def main() -> None:
    restaurante = Restaurante("JoelFood")

    opcion: str = ""
    while opcion != "6":
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            registrar_bebida(restaurante)
        elif opcion == "3":
            registrar_cliente(restaurante)
        elif opcion == "4":
            listar_productos(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            print("\nGracias por usar el sistema de JoelFood. ¡Hasta pronto!")
        else:
            print("\nOpción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()
