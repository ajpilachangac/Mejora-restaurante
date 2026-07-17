from typing import List

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    def __init__(self, nombre_restaurante: str) -> None:
        self.nombre_restaurante: str = nombre_restaurante
        self.__productos: List[Producto] = []
        self.__clientes: List[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        if self.__existe_codigo(producto.codigo):
            return False
        self.__productos.append(producto)
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        if self.__existe_identificacion(cliente.identificacion):
            return False
        self.__clientes.append(cliente)
        return True

    def listar_productos(self) -> List[str]:
        return [producto.mostrar_informacion() for producto in self.__productos]

    def listar_clientes(self) -> List[str]:
        return [cliente.mostrar_informacion() for cliente in self.__clientes]

    def __existe_codigo(self, codigo: str) -> bool:
        return any(producto.codigo == codigo for producto in self.__productos)

    def __existe_identificacion(self, identificacion: str) -> bool:
        return any(cliente.identificacion == identificacion for cliente in self.__clientes)
